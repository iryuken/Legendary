#!/usr/bin/env python3
"""Sample /proc while a run.sh session runs, for stall attribution.

Usage:
  tools/stall-sampler.py --out /tmp/opencode/stall-attr --timeout 420 -- \
      ./run.sh /mnt/naveen/GTA6/game_scarlett_master.exe

The sampler starts the command in a new session, then records, at 10 Hz:

  procs.csv    one row per process in the session (or matching a marker, or
               named by --watch-comm/--watch-pid): utime/stime, state, RSS,
               and the I/O counters from /proc/<pid>/io
  threads.csv  one row per thread: utime/stime, state, wchan, context switches,
               schedstat run/wait, delayacct block time, I/O counters
  system.csv   CPU frequency, GPU busy, load, memory, PSI, disk counters
  sensors.jsonl  raw `sensors -j` every 2 s (temperatures and power)
  events.log   start/end, process discoveries, timeouts

`perf`, `pidstat` and `strace` are not required. On systems with
`ptrace_scope=1`, `/proc/<pid>/task/<tid>/syscall` and `.../stack` are not
readable by a sibling process; this sampler deliberately relies on `wchan`
and thread state instead, which need no ptrace.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

MARKERS = (
    "game_scarlett",
    "wineserver",
    "victory.exe",
    "umu-run",
    "proton",
    "gamescope",
)
CLK_TCK = os.sysconf("SC_CLK_TCK")
PAGE_SIZE = os.sysconf("SC_PAGE_SIZE")
STOP = False


def on_signal(_signum, _frame):
    global STOP
    STOP = True


def read_text(path: str) -> str:
    try:
        return Path(path).read_text(errors="replace")
    except OSError:
        return ""


def read_int(path: str, default: int = 0) -> int:
    text = read_text(path).strip()
    if not text:
        return default
    try:
        return int(text)
    except ValueError:
        return default


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="microseconds")


def proc_stat(pid: int) -> dict | None:
    text = read_text(f"/proc/{pid}/stat")
    if not text:
        return None
    rp = text.rfind(")")
    lp = text.find("(")
    if lp < 0 or rp < 0:
        return None
    comm = text[lp + 1 : rp]
    fields = text[rp + 2 :].split()
    if len(fields) < 40:
        return None

    def field(n: int) -> int:
        i = n - 3
        if i < 0 or i >= len(fields):
            return 0
        try:
            return int(fields[i])
        except ValueError:
            return 0

    return {
        "comm": comm,
        "state": fields[0],
        "ppid": field(4),
        "pgrp": field(5),
        "session": field(6),
        "utime": field(14),
        "stime": field(15),
        "num_threads": field(20),
        "starttime": field(22),
        "rss": field(24),
        "delayacct": field(42),
    }


def cmdline(pid: int) -> str:
    raw = read_text(f"/proc/{pid}/cmdline")
    return raw.replace("\0", " ").strip()[:400]


def status_fields(pid: int, tid: int | None = None) -> dict[str, str]:
    path = f"/proc/{pid}/status" if tid is None else f"/proc/{pid}/task/{tid}/status"
    out: dict[str, str] = {}
    for line in read_text(path).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            out[key.strip()] = value.strip()
    return out


def thread_schedstat(pid: int, tid: int) -> tuple[int, int]:
    parts = read_text(f"/proc/{pid}/task/{tid}/schedstat").split()
    if len(parts) >= 2:
        try:
            return int(parts[0]), int(parts[1])
        except ValueError:
            pass
    return 0, 0


def thread_wchan(pid: int, tid: int) -> str:
    return read_text(f"/proc/{pid}/task/{tid}/wchan").strip() or "-"


def thread_comm(pid: int, tid: int) -> str:
    return read_text(f"/proc/{pid}/task/{tid}/comm").strip() or "?"


IO_FIELDS = ("rchar", "wchar", "syscr", "syscw", "read_bytes", "write_bytes")
DISK_NAMES = ("sdb", "nvme0n1")
DISK_FIELDS = tuple(
    f"disk_{name}_{field}"
    for name in DISK_NAMES
    for field in ("sectors_read", "sectors_written", "ms_io", "weighted_ms_io", "inflight")
)


def io_counters(path: str) -> dict[str, int]:
    out = dict.fromkeys(IO_FIELDS, 0)
    for line in read_text(path).splitlines():
        key, sep, value = line.partition(": ")
        if not sep or key not in out:
            continue
        try:
            out[key] = int(value)
        except ValueError:
            continue
    return out


def disk_stats() -> dict[str, int]:
    out: dict[str, int] = {}
    wanted = ("sdb", "nvme0n1")
    fields = (
        "reads",
        "reads_merged",
        "sectors_read",
        "ms_reading",
        "writes",
        "writes_merged",
        "sectors_written",
        "ms_writing",
        "inflight",
        "ms_io",
        "weighted_ms_io",
    )
    for line in read_text("/proc/diskstats").splitlines():
        parts = line.split()
        if len(parts) < 14 or parts[2] not in wanted:
            continue
        name = parts[2]
        for field, value in zip(fields, parts[3:14]):
            try:
                out[f"disk_{name}_{field}"] = int(value)
            except ValueError:
                out[f"disk_{name}_{field}"] = 0
    return out


def cpu_freq_mhz() -> tuple[int, int]:
    freqs: list[int] = []
    for path in Path("/sys/devices/system/cpu").glob("cpu[0-9]*/cpufreq/scaling_cur_freq"):
        try:
            freqs.append(int(path.read_text()))
        except (OSError, ValueError):
            continue
    if freqs:
        return sum(freqs) // len(freqs) // 1000, max(freqs) // 1000
    avg = read_int("/sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_avg_freq")
    return avg // 1000, avg // 1000


def gpu_busy() -> str:
    vals: list[str] = []
    for path in sorted(Path("/sys/class/drm").glob("card[0-9]*/device/gpu_busy_percent")):
        card = path.parent.parent.name
        vals.append(f"{card}:{read_int(str(path))}")
    return ";".join(vals)


def psi() -> dict[str, str]:
    out: dict[str, str] = {}
    for name in ("cpu", "io", "memory"):
        for line in read_text(f"/proc/pressure/{name}").splitlines():
            parts = line.split()
            if not parts:
                continue
            kind = parts[0]
            values = dict(part.split("=", 1) for part in parts[1:] if "=" in part)
            for key in ("avg10", "avg60", "avg300", "total"):
                if key in values:
                    out[f"psi_{name}_{kind}_{key}"] = values[key]
    return out


def meminfo() -> dict[str, str]:
    out: dict[str, str] = {}
    for line in read_text("/proc/meminfo").splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            continue
        if key in ("MemAvailable", "SwapFree", "Dirty", "Writeback"):
            out[key] = value.strip().split()[0] if value.strip() else "0"
    return out


def sensors_json() -> str:
    try:
        result = subprocess.run(
            ["sensors", "-j"], capture_output=True, text=True, timeout=2
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ""


def loadavg() -> tuple[str, str, str]:
    parts = read_text("/proc/loadavg").split()
    if len(parts) >= 3:
        return parts[0], parts[1], parts[2]
    return "0", "0", "0"


def collect_pids(
    session: int, watch_pids: set[int], watch_comms: set[str]
) -> list[tuple[int, dict, str]]:
    found: list[tuple[int, dict, str]] = []
    try:
        entries = list(os.scandir("/proc"))
    except OSError:
        return found
    for entry in entries:
        if not entry.name.isdigit():
            continue
        pid = int(entry.name)
        stat = proc_stat(pid)
        if stat is None:
            continue
        line = cmdline(pid)
        if (
            stat["session"] == session
            or any(marker in line for marker in MARKERS)
            or pid in watch_pids
            or stat["comm"] in watch_comms
        ):
            found.append((pid, stat, line))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, help="output directory")
    parser.add_argument(
        "--timeout",
        type=float,
        default=420.0,
        help="seconds to sample before terminating the session (default 420)",
    )
    parser.add_argument(
        "--after",
        type=float,
        default=10.0,
        help="seconds to keep sampling after the command exits (default 10)",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=0.1,
        help="sampling interval in seconds (default 0.1)",
    )
    parser.add_argument(
        "--sensors-every",
        type=float,
        default=2.0,
        help="seconds between `sensors -j` calls (default 2)",
    )
    parser.add_argument(
        "--watch-pid",
        type=int,
        action="append",
        default=[],
        help="sample this process too, even outside the session (repeatable)",
    )
    parser.add_argument(
        "--watch-comm",
        action="append",
        default=[],
        help="sample processes with this comm too, e.g. mount.ntfs-3g (repeatable)",
    )
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        parser.error("no command after --")
    watch_pids = set(args.watch_pid)
    watch_comms = set(args.watch_comm)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    threads_path = out / "threads.csv"
    procs_path = out / "procs.csv"
    system_path = out / "system.csv"
    sensors_path = out / "sensors.jsonl"
    events_path = out / "events.log"

    signal.signal(signal.SIGINT, on_signal)
    signal.signal(signal.SIGTERM, on_signal)

    events = events_path.open("w", buffering=1)
    events.write(f"utc={utc_now()} command={' '.join(command)}\n")
    events.write(f"clk_tck={CLK_TCK} page_size={PAGE_SIZE}\n")

    env = os.environ.copy()
    child = subprocess.Popen(
        command,
        stdout=open(out / "run.log", "w"),
        stderr=subprocess.STDOUT,
        start_new_session=True,
        env=env,
    )
    session = child.pid
    events.write(f"utc={utc_now()} child_pid={child.pid} session={session}\n")

    threads_file = threads_path.open("w", newline="")
    procs_file = procs_path.open("w", newline="")
    system_file = system_path.open("w", newline="")
    threads_writer = csv.writer(threads_file, lineterminator="\n")
    procs_writer = csv.writer(procs_file, lineterminator="\n")
    system_writer = csv.writer(system_file, lineterminator="\n")

    threads_writer.writerow(
        [
            "mono_ns",
            "utc",
            "pid",
            "tid",
            "comm",
            "state",
            "wchan",
            "utime",
            "stime",
            "delayacct",
            "vol_cs",
            "nonvol_cs",
            "sched_run_ns",
            "sched_wait_ns",
            "rchar",
            "read_bytes",
        ]
    )
    procs_writer.writerow(
        [
            "mono_ns",
            "utc",
            "pid",
            "ppid",
            "session",
            "comm",
            "state",
            "utime",
            "stime",
            "num_threads",
            "rss_kb",
            *IO_FIELDS,
            "cmdline",
        ]
    )
    system_writer.writerow(
        [
            "mono_ns",
            "utc",
            "cpu_avg_mhz",
            "cpu_max_mhz",
            "gpu_busy",
            "load1",
            "load5",
            "load15",
            "mem_available_kb",
            "swap_free_kb",
            "dirty_kb",
            "writeback_kb",
            "psi_cpu_some_avg10",
            "psi_io_some_avg10",
            "psi_io_full_avg10",
            "psi_memory_some_avg10",
            "psi_memory_full_avg10",
            *DISK_FIELDS,
        ]
    )

    sensors_file = sensors_path.open("w", buffering=1)
    start = time.monotonic()
    next_sample = start
    next_sensors = start
    seen: set[int] = set()
    child_exit: float | None = None
    timed_out = False

    try:
        while not STOP:
            now = time.monotonic()
            if child.poll() is not None and child_exit is None:
                child_exit = now
                events.write(f"utc={utc_now()} child exited code={child.returncode}\n")
            if child_exit is not None and now - child_exit >= args.after:
                break
            if now - start >= args.timeout:
                timed_out = True
                events.write(f"utc={utc_now()} timeout after {args.timeout:.0f}s\n")
                break
            if now < next_sample:
                time.sleep(min(next_sample - now, 0.05))
                continue
            next_sample = now + args.interval

            mono = time.monotonic_ns()
            utc = utc_now()
            avg_mhz, max_mhz = cpu_freq_mhz()
            load1, load5, load15 = loadavg()
            mem = meminfo()
            pressure = psi()
            disks = disk_stats()
            system_writer.writerow(
                [
                    mono,
                    utc,
                    avg_mhz,
                    max_mhz,
                    gpu_busy(),
                    load1,
                    load5,
                    load15,
                    mem.get("MemAvailable", ""),
                    mem.get("SwapFree", ""),
                    mem.get("Dirty", ""),
                    mem.get("Writeback", ""),
                    pressure.get("psi_cpu_some_avg10", ""),
                    pressure.get("psi_io_some_avg10", ""),
                    pressure.get("psi_io_full_avg10", ""),
                    pressure.get("psi_memory_some_avg10", ""),
                    pressure.get("psi_memory_full_avg10", ""),
                    *(disks.get(field, 0) for field in DISK_FIELDS),
                ]
            )
            system_file.flush()

            if now >= next_sensors:
                next_sensors = now + args.sensors_every
                raw = sensors_json()
                if raw:
                    sensors_file.write(
                        json.dumps({"mono_ns": mono, "utc": utc, "json": raw}) + "\n"
                    )

            for pid, stat, line in collect_pids(session, watch_pids, watch_comms):
                if pid not in seen:
                    seen.add(pid)
                    events.write(
                        f"utc={utc} pid={pid} ppid={stat['ppid']} "
                        f"comm={stat['comm']} cmdline={line}\n"
                    )
                rss_kb = stat["rss"] * PAGE_SIZE // 1024
                counters = io_counters(f"/proc/{pid}/io")
                procs_writer.writerow(
                    [
                        mono,
                        utc,
                        pid,
                        stat["ppid"],
                        stat["session"],
                        stat["comm"],
                        stat["state"],
                        stat["utime"],
                        stat["stime"],
                        stat["num_threads"],
                        rss_kb,
                        *(counters[field] for field in IO_FIELDS),
                        line,
                    ]
                )
                try:
                    tids = [int(t) for t in os.listdir(f"/proc/{pid}/task") if t.isdigit()]
                except OSError:
                    continue
                for tid in tids:
                    tstat = proc_stat_thread(pid, tid)
                    if tstat is None:
                        continue
                    status = status_fields(pid, tid)
                    run_ns, wait_ns = thread_schedstat(pid, tid)
                    counters = io_counters(f"/proc/{pid}/task/{tid}/io")
                    threads_writer.writerow(
                        [
                            mono,
                            utc,
                            pid,
                            tid,
                            thread_comm(pid, tid),
                            tstat["state"],
                            thread_wchan(pid, tid),
                            tstat["utime"],
                            tstat["stime"],
                            tstat["delayacct"],
                            status.get("voluntary_ctxt_switches", ""),
                            status.get("nonvoluntary_ctxt_switches", ""),
                            run_ns,
                            wait_ns,
                            counters["rchar"],
                            counters["read_bytes"],
                        ]
                    )
            procs_file.flush()
            threads_file.flush()
    finally:
        events.write(f"utc={utc_now()} stopping timed_out={timed_out}\n")
        if child.poll() is None or timed_out:
            try:
                os.killpg(session, signal.SIGTERM)
            except ProcessLookupError:
                pass
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline and child.poll() is None:
                time.sleep(0.1)
            try:
                os.killpg(session, signal.SIGKILL)
            except ProcessLookupError:
                pass
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
        threads_file.close()
        procs_file.close()
        system_file.close()
        sensors_file.close()
        events.close()
    return 0


def proc_stat_thread(pid: int, tid: int) -> dict | None:
    text = read_text(f"/proc/{pid}/task/{tid}/stat")
    if not text:
        return None
    rp = text.rfind(")")
    lp = text.find("(")
    if lp < 0 or rp < 0:
        return None
    fields = text[rp + 2 :].split()
    if len(fields) < 40:
        return None

    def field(n: int) -> int:
        i = n - 3
        if i < 0 or i >= len(fields):
            return 0
        try:
            return int(fields[i])
        except ValueError:
            return 0

    return {
        "state": fields[0],
        "utime": field(14),
        "stime": field(15),
        "delayacct": field(42),
    }


if __name__ == "__main__":
    sys.exit(main())
