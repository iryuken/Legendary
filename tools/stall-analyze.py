#!/usr/bin/env python3
"""Summarize a stall-sampler capture.

Usage: stall-analyze.py CAPTURE_DIR [--game-comm NAME] [--device NAME]

Reads procs.csv, threads.csv, system.csv and an optional dstorage.log from
CAPTURE_DIR.  Nothing is written.  Paths and process/device names are
arguments, not constants.
"""

from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone


def read_csv(path: str) -> list[dict[str, str]]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def pct(values: list[int], q: float) -> int:
    values = sorted(values)
    return values[min(len(values) - 1, int(len(values) * q))]


def find_game(procs: list[dict[str, str]], comm: str) -> str:
    skip = {"python3", "bash", "sh", "tail", "start.exe", "wineserver", "wine", "sleep"}
    for row in procs:
        if row["comm"] in skip:
            continue
        if row["comm"] == comm or "victory.exe" in row["cmdline"]:
            return row["pid"]
    raise SystemExit(f"game process ({comm}) not found")


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("capture", help="directory written by tools/stall-sampler.py")
    ap.add_argument("--game-comm", default="main", help="comm of the title process")
    ap.add_argument("--device", default="sdb", help="block device to report")
    args = ap.parse_args()

    cap = args.capture
    procs = read_csv(os.path.join(cap, "procs.csv"))
    threads = read_csv(os.path.join(cap, "threads.csv"))
    system = read_csv(os.path.join(cap, "system.csv"))
    game = find_game(procs, args.game_comm)
    print(f"game pid {game}")

    print("\n== processes with I/O (MB over the capture, peak MB/s of read_bytes)")
    by_pid: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in procs:
        by_pid[(row["pid"], row["comm"])].append(row)
    ranked = sorted(by_pid.items(), key=lambda kv: -int(kv[1][-1]["rchar"]))
    for (pid, comm), rows in ranked:
        rows.sort(key=lambda r: r["utc"])
        rchar = int(rows[-1]["rchar"]) - int(rows[0]["rchar"])
        rbytes = int(rows[-1]["read_bytes"]) - int(rows[0]["read_bytes"])
        if rchar < 1 << 20 and rbytes < 1 << 20:
            continue
        rates = []
        for a, b in zip(rows, rows[1:]):
            dt = (parse_time(b["utc"]) - parse_time(a["utc"])).total_seconds()
            if dt > 0 and int(b["read_bytes"]) >= int(a["read_bytes"]):
                rates.append((int(b["read_bytes"]) - int(a["read_bytes"])) / dt)
        print(
            f"  {comm:18s} pid={pid:7s} rchar={rchar / 1e6:9.1f} "
            f"read_bytes={rbytes / 1e6:9.1f} peak={max(rates, default=0) / 1e6:7.1f} MB/s"
        )

    key_reads = f"disk_{args.device}_sectors_read"
    key_writes = f"disk_{args.device}_sectors_written"
    key_ms = f"disk_{args.device}_ms_io"
    per_sec: dict[str, list[float]] = defaultdict(lambda: [0.0, 0.0, 0.0])
    prev = None
    for row in system:
        if prev is not None:
            dt = (int(row["mono_ns"]) - int(prev["mono_ns"])) / 1e9
            if dt > 0:
                r = (int(row[key_reads]) - int(prev[key_reads])) * 512 / dt / 1e6
                w = (int(row[key_writes]) - int(prev[key_writes])) * 512 / dt / 1e6
                busy = (int(row[key_ms]) - int(prev[key_ms])) / dt / 10
                sec = per_sec[row["utc"][:19]]
                sec[0] += r / 10
                sec[1] += w / 10
                sec[2] = max(sec[2], busy)
        prev = row
    print(f"\n== {args.device} per second (MB/s, %busy) where read > 1 MB/s or busy > 5%")
    for sec in sorted(per_sec):
        r, w, busy = per_sec[sec]
        if r > 1 or busy > 5:
            print(f"  {sec[11:19]} read={r:7.1f} write={w:6.1f} busy={busy:5.1f}%")
    print(
        f"  peak read {max((v[0] for v in per_sec.values()), default=0):.1f} MB/s, "
        f"peak busy {max((v[2] for v in per_sec.values()), default=0):.1f}%"
    )

    log = os.path.join(cap, "dstorage.log")
    if not os.path.exists(log):
        print(f"\n== no dstorage log at {log}")
        return 0

    total: list[int] = []
    exec_ms: list[int] = []
    src_bytes = 0
    dst_bytes = 0
    by_lane: dict[str, list[int]] = defaultdict(list)
    for line in open(log, errors="replace"):
        p = line.rstrip("\n").split("\t")
        if not p or p[0] != "R" or len(p) < 13:
            continue
        try:
            enq, now = int(p[8]), int(p[11])
            src, dst = int(p[5]), int(p[6])
        except ValueError:
            continue
        total.append(now - enq)
        run = now - int(p[10])
        exec_ms.append(run)
        src_bytes += src
        dst_bytes += dst
        by_lane[p[1]].append(now - enq)

    print(
        f"\n== dstorage: {len(total)} requests, {src_bytes / 1e9:.2f} GB source, "
        f"{dst_bytes / 1e9:.2f} GB destination"
    )
    for name, values in (("queued (enqueue->done)", total), ("executing (pread)", exec_ms)):
        print(
            f"  {name:24s} p50={pct(values, 0.5):6d} p90={pct(values, 0.9):6d} "
            f"p99={pct(values, 0.99):6d} max={max(values):6d} mean={sum(values) / len(values):6.0f} ms"
        )
    print("  per lane (n, queued p50 / p90 / max):")
    for lane in sorted(by_lane, key=int):
        v = by_lane[lane]
        print(f"    lane {lane:>2s}: {len(v):5d}  {pct(v,0.5):6d} / {pct(v,0.9):6d} / {max(v):6d} ms")

    print("\n== dstorage workers in uninterruptible sleep, per 100 ms (top 30)")
    by_tid: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in threads:
        if row["pid"] == game:
            by_tid[row["tid"]].append(row)
    buckets: dict[str, Counter] = defaultdict(Counter)
    for tid, rows in by_tid.items():
        rows.sort(key=lambda r: r["utc"])
        comm = rows[0]["comm"]
        for row in rows:
            b = buckets[row["utc"][:21]]
            prefix = "stream" if comm.startswith("dstorage") else "title"
            b[f"{prefix}_{row['state']}"] += 1
            if row["state"] == "D":
                b["wchan_" + row["wchan"]] += 1
    shown = 0
    for key in sorted(buckets):
        b = buckets[key]
        if b["stream_D"] < 3:
            continue
        print(
            f"  {key[11:23]} stream D={b['stream_D']:2d} title R={b['title_R']:3d} "
            f"D={b['title_D']:2d} wchan={b.get('wchan_folio_wait_bit_common', 0):2d}"
        )
        shown += 1
        if shown >= 30:
            print("  ...")
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
