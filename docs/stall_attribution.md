# Stall attribution — 0.5–2 s frame hitches on the Series-S build

Status, 29 Nov 2026: **root cause found — asset streaming from a queue-depth-1 USB HDD.** The stalls are not in Victory's submission path and not on the GPU. The write-watch, texture, descriptor and command-submission paths are ruled out for the long hitches; the gate does not authorize rewriting them.

## Bottom line

The title streams **1.37 GB in 48,679 small reads** from `/mnt/naveen` — a 1.8 TB USB HDD behind `ntfs-3g` with **device queue depth 1**. The disk is 100% busy for essentially the whole capture. A single `pread` takes **44 ms median / 82 ms mean**; the dstorage scheduler queue reaches **~4,200 outstanding requests**, with **2.16 s median / 13.2 s p90** from enqueue to completion. When a frame needs a request at the back of that queue, it waits 1.2–1.7 s. During those exact windows Victory's prepare path costs **0.5–2.2 ms** and the GPU costs **0 ms**; write-watch askings are **0–6.8 ms**. The wait is the title waiting for its own asset reads, not host work.

## How it was measured

- Build `8654f6e8c5adc13b6284e8e574c6b48d734e49a8`, diag `target/x86_64-pc-windows-gnu/diag/victory.exe`, `./run.sh`, `VICTORY_CONSOLE=series-s`, 4 GB card buffers (`MIN_KB=64`, `MIN_MB=1`, `MB=512`), render scale 0.667, `PROTON - Experimental` / Wine 11.0, no gamescope.
- Capture 1: `/tmp/opencode/stall-attr`, 18:47–18:54 UTC, 100 ms sampling.
- Capture 2: `/tmp/opencode/stall-attr2`, 19:15:32–19:22:31 UTC, 100 ms sampling, `VICTORY_DSTORAGE_LOG`, `--watch-comm mount.ntfs-3g`.
- `tools/stall-sampler.py`: `/proc`-only (no `perf`, `pidstat`, `strace`; `ptrace_scope=1` blocks `syscall`/`stack`). Per-thread utime/stime, state, `wchan`, context switches, `schedstat`, per-process and per-thread `/io`, `/proc/diskstats`, PSI, CPU freq, GPU busy, sensors.
- `tools/stall-analyze.py CAPTURE_DIR --device sdb` reproduces the tables below.
- The game's `fps, ms/frame` lines are window means over a ≥1 s interval (text cadence ~5 s), not single frames. A `0.6 fps / 1715 ms` line means roughly three frames took ~1.7 s each for the whole window.

## Timeline

Capture 2, slow windows (all times UTC). Queue depth is the number of dstorage requests enqueued and not yet complete at that second; stream-D is the count of dstorage workers in `D`.

| time | window fps | ms/frame | prepare | GPU | write-watch | queue depth | stream D | title spinner CPU |
|---|---|---|---|---|---|---|---|---|
| 19:16:00 | 4.4 | 226.7 | ~0.2 ms | 0 ms | — | 1101 | 12 | — |
| 19:18:19 | 6.5 | 153.4 | ~0.2 ms | 0 ms | — | 521 | many | — |
| 19:19:53 | 0.8 | 1308.6 | 13.7 ms | 0 ms | 6.8 ms | 1544 | 5 | — |
| 19:20:11 | 0.8 | 1211.5 | 0.6 ms | 0 ms | 0.1 ms | 319 | 6 | — |
| 19:20:17 | 1.9 | 532.1 | ~0.2 ms | 0 ms | — | 1284 | 8 | — |
| 19:20:53 | 0.6 | 1544.7 | 2.2 ms | 0 ms | 0.8 ms | 482 | 3 | — |
| 19:21:03 | 0.6 | 1715.5 | 0.5 ms | 0 ms | 0.0 ms | 1399 | 6 | 1590 ms / 1716 ms |
| 19:21:10 | 2.1 | 468.6 | ~0.2 ms | 0 ms | — | 594 | — | — |
| 19:21:29 | 1.1 | 885.9 | 1.8 ms | 0 ms | 0.0 ms | 575 | — | — |
| 19:21:41 | 2.1 | 477.5 | ~0.2 ms | 0 ms | — | 1801 | — | — |
| 19:22:18 | 0.7 | 1464.0 | 1.6 ms | 0 ms | 5.8 ms | 313 | 3+ | 360 ms / 1464 ms |

Healthy windows sit at 30.0 fps / 33.3 ms with the same sub-millisecond prepare cost. The game presents 8,192 frames in ~410 s (19.8 fps mean) — the stalls are intermittent windows, not a uniform slowdown.

Capture 1, for comparison:

| time | window ms | prepare | GPU | note |
|---|---|---|---|---|
| 18:53:05 | 2034.8 | 0.4 ms | 0 ms | 12 dstorage workers in `D`, `folio_wait_bit_common`; GPU idle 6–7%; PSI io-full 43–62% |
| 18:53:32 | 551.7 | 14.5 ms | 0 ms | same streaming backlog |
| 18:54:53 | 166.3 | 135.5 ms | 0 ms | **different, smaller mechanism**: 99.2 ms write-watch, 35.6 ms textures; one 2358.5 ms asking reported as a window peak, overlapped other work |

Only the third capture-1 window has meaningful host cost, and it is 8× smaller than the streaming hitches.

## Thread ownership and the blocked chain

Per-thread samples during the slow windows give the full chain:

1. `dstorage 0..11` (PID 3731951, TIDs 3732408–3732419) in state `D`, `wchan=folio_wait_bit_common` — blocked in a buffered page-cache read, waiting for the page folio to fill.
2. Some samples show `fuse_chan_send` on the same workers — handing the read to the FUSE daemon.
3. `mount.ntfs-3g` PID 2800302 (the `sdb2` daemon) in `D` for 16 of 17 samples in the 19:21:03 window — the kernel-side wait for the USB device.
4. Device `/dev/sdb`: `rotational=1`, `TRAN=usb`, driver `usb-storage` (BOT, not UAS), `device/queue_depth=1`, `nr_requests=2`, `read_ahead_kb=2048`, scheduler `bfq`. One command in flight, no NCQ.
5. Title thread 3732555 is `R` for 17/17 samples in that window, using **1590 ms of CPU in 1716 ms**, `wchan=0`: a user-space spin polling for completion. It is the *waiter*, not the blocker; it would notice a completion immediately.

So: **title poll → dstorage worker blocked in page-cache read → FUSE → ntfs-3g blocked → USB HDD with depth 1**. Twelve workers cannot overlap on a depth-1 device; they only interleave seeks and deepen the queue.

## Request-level evidence

From `VICTORY_DSTORAGE_LOG` (48,679 `R` records, 77 files):

| measure | p50 | p90 | p99 | max | mean |
|---|---|---|---|---|---|
| queued: enqueue → done | 2,159 ms | 13,156 ms | 25,728 ms | 30,108 ms | 4,757 ms |
| executing: `pread` duration | 44 ms | 158 ms | 630 ms | 14,041 ms | 82 ms |

- 1.37 GB source → 3.03 GB destination in ~410 s: **3.3 MB/s source throughput**, against 0.3–64 MB/s instantaneous at the device.
- 99.3% of `(file, offset, size)` triples are unique: the title is genuinely streaming new data, not re-reading evicted pages. Page-cache thrash from memory pressure is not the cause.
- Queue depth sweeps to 4,199; all 17 queues were created with `priority=2`, i.e. one priority class — the scheduler has no priority signal to separate a frame-critical read from bulk preload.
- The `M` lines (title mapping cost) stay sub-millisecond in these windows; the spin is on status, not on mapping.

## Device evidence

- `/mnt/naveen` = `/dev/sdb2`, `fuseblk`, mounted by `mount.ntfs-3g` (PID 2800302); PID 948734 is a second ntfs-3g over `/dev/sda2`.
- Disk: `WDC WD20SDZW-59Z3CS0`, 1.8 TB, USB 3.0 mass storage (5000M), `rotational=1`, `queue_depth=1`.
- `/proc/diskstats`: `sdb` at 95–101% busy for nearly every second of the 410 s run, read rate 0.3–64 MB/s. High busy with low throughput is the seek-bound signature, not a bandwidth limit.
- The per-process `read_bytes` of the game is only 17.3 MB while `rchar` is 2.9 GB: the FUSE daemon does the block I/O, so the game's own `/io` undercounts it. ntfs-3g's `/io` is unreadable (root-owned); disk counters are the reliable measure.

## Alternatives eliminated

| Hypothesis | Evidence against | Verdict |
|---|---|---|
| GPU-bound | 0 ms GPU time in every slow window; GPU busy 6–7% | ruled out |
| Host submission / prepare | 0.5–2.2 ms of 1,211–1,715 ms | ruled out |
| Write-watch (`NtGetWriteWatch`, `PAGEMAP_SCAN`) | 0–6.8 ms per slow window in capture 2; 99.2 ms only in the 166 ms capture-1 window | not the cause of long stalls |
| Texture / descriptor rewrites | 0.3 ms textures, copies 0.0–0.2 MB | no evidence |
| Command-submission lock | sub-millisecond in `preparing` | no evidence |
| Page-cache eviction re-reads | 99.3% unique offsets | ruled out |
| CPU starvation | one spinner at ~100% of one core on a 6-core/12-thread CPU; load and PSI CPU low, PSI io-full 43–72% | ruled out |
| THP helper | no `.thp` file and no `32-bit heap are private memory` lines in either capture; helper never engaged | not a factor |
| Swap / memory pressure | 5.4 GiB swap used during the run, but no repeated reads; consequence, not cause | not the cause |

The planned `VICTORY_ASK_NORESET=1` A/B is therefore unnecessary: the built-in per-phase accounting already separates write-watch (milliseconds) from the stall (seconds). Do not spend a 7-minute arm on it.

## Decision matrix

| Candidate change | Evidence | Expected effect | Risk | Decision |
|---|---|---|---|---|
| Move asset volume to NVMe/SSD | 100% busy depth-1 HDD, 3.3 MB/s, 30 s tail latency | Removes the cause; largest gain | Blocked — 131 GB of assets vs 35 GB free on root and 43 GB on `/mnt/new` | Structural fix, cannot do now |
| Make dstorage worker count an env knob and test 1 / 2 / 4 vs 12 | 12 workers on depth-1 device; queue depth 4,199 | Shorter queue, fewer interleaved seeks, lower tail latency; total throughput uncertain | Low — diagnostic knob, default unchanged | **Do this next** |
| Raise `read_ahead_kb` / `fadvise(WILL_SEQUENTIAL)` on asset files | 28 KiB median requests, 2 MB current readahead | Could turn scattered reads into sequential prefetch | Low; may fetch useless pages if offsets are scattered | Test after worker count, one variable at a time |
| Reduce how much the title streams | 1.37 GB genuinely new data | Would fix capacity, but no lever without changing game behavior | High | No |
| `VICTORY_ASK_NORESET=1` | Already 0–6.8 ms in slow windows | None measurable | Low | Skip |
| Write-watch / texture / descriptor / command-submission rewrites | Under 2.2 ms combined in slow windows | None for these stalls | High — touches validated hot paths | **Not authorized by the gate** |

## Recommended next change

Add `VICTORY_DSTORAGE_WORKERS=<n>` to `crates/victory-hle/src/modules/dstorage.rs` as an override of `available_parallelism()` (default unchanged), then A/B **1, 2, 4 vs 12 workers** on the same 7-minute world period at `series-s`, render scale 0.667, 4 GB card buffers. Compare: dstorage queued p50/p90, MB/s, count of windows below 25 fps, and longest window. Change one variable per arm; keep `/sys/block/sdb/queue/read_ahead_kb` at 2048 until those arms are done.

Acceptance criteria for calling a worker count an improvement:

- queued p50 < 500 ms and p90 < 3,000 ms (from 2,159 / 13,156 ms);
- at least 90% of logged windows at ≥25 fps, with no window below 100 ms;
- GPU still executing real commands (`frame presented` lines, nonzero draws, GPU busy above idle) — no cheating by suppressing work;
- no new HLE/dstorage errors, and the same save/scene period used for both arms.

If no worker count clears the gate, the next lever is device-level readahead; if that also fails, the only remaining fix is moving the assets to an SSD. Do not fall back to the write-watch/texture/submission paths on the strength of capture 1's 166 ms window — it is a different, 8× smaller mechanism.

## Reproduce

```
python3 tools/stall-sampler.py --out CAPTURE --timeout 420 --after 10 \
  --watch-comm mount.ntfs-3g -- ./run.sh /mnt/naveen/GTA6/game_scarlett_master.exe
VICTORY_DSTORAGE_LOG=CAPTURE/dstorage.log  # set in the sampler's environment
python3 tools/stall-analyze.py CAPTURE --device sdb
```

Environment used: `VICTORY_CONSOLE=series-s`, `VICTORY_HUD=0`, `VICTORY_LOG=info`, `VICTORY_CARD_BUFFERS_MIN_KB=64`, `VICTORY_CARD_BUFFERS_MIN_MB=1`, `VICTORY_CARD_BUFFERS_MB=512`, `VICTORY_RENDER_SCALE=0.667`, `WINEDLLOVERRIDES='d3d12,d3d12core,dxgi=n,b'`, `MESA_VK_DEVICE_SELECT='1002:743f!'`, `RUN_BUILD_GAME=0`, `RUN_BUILD_WINE=0`.
