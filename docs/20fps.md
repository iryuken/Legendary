# The 20 fps pass: profile, arms, and the ceiling

Status, 29 Nov: **20 fps was not reached; best is 108.8 ms (9.2 fps).**
On a fixed save, Series X, 1080p, render scale 0.667, the median frame went
from **157.7 ms to 108.8 ms** in two rounds: nine memory-path switches took
it to 135.7, then `WC_NO_BACK`, `PORT_CONSTANTS` and `ASK_QUIET` took it to
108.8 (Round 2 below). The GPU is idle behind the CPU; what is left is the
per-frame sync work on the submitting thread, and the target still needs
another 59 ms.

## How it was measured

- Save: `GTA6SAVES/Manual Save`, copied over the prefix's
  `AppData/Local/victory/data/7952987A` before every arm, so each run starts
  from the same slot (the live save drifts between runs and changes the
  scene).
- `--console series-x`, 1920x1080, `VICTORY_RENDER_SCALE=0.667`, 480 s arms
  (660 s for the two validations), world period only: the median of the 5 s
  frame windows after the first window with more than 1,000 draws.
- Same Proton (GE-Proton11-14-vt), same machine (Ryzen 5 5600G, RX 6700 XT),
  same sweep (`tools/linux-sweep/run.sh`).

## Arms

Each row adds one switch to the row above; `median` is the world-period
median, `p95` the 95th percentile of the windows.

| arm | added | median | p95 | verdict |
|---|---|---|---|---|
| baseline | — | 157.7 | 193.3 | |
| relaycopy | `VICTORY_RELAY_COPY=1` | 154.4 | 205.5 | keep: copy-back 73.7 → 30.8 ms |
| copycompare | `VICTORY_COPY_COMPARE=1` | 145.9 | 194.4 | keep: 48 of 68 MB written found unchanged |
| copybeside | `VICTORY_COPY_BESIDE=1` | 143.1 | 177.8 | keep |
| storebeside | `VICTORY_STORE_BESIDE=1` | 141.4 | 184.2 | keep: guard wait 27.3 → 11.2 ms |
| late1024 | `VICTORY_LATE_WAIT_LISTS=1024` | 140.4 | 176.8 | keep |
| card64 | `VICTORY_CARD_BUFFERS_MIN_KB=64`, `_MB=1536` | 139.2 | 179.8 | keep |
| texturenowait | `VICTORY_TEXTURE_NO_WAIT=1` | 138.0 | 173.7 | keep |
| join8 | `VICTORY_JOIN_PARTS=8` | 156.6 | 221.0 | drop |
| light0 | `VICTORY_LIGHT_REFRESH=0` | 195.9 | 221.9 | drop |
| minmb16 | `VICTORY_CARD_BUFFERS_MIN_MB=16` | 215.4 | 233.2 | drop |
| wide4 / wide6 | `VICTORY_WIDE_THREADS=4/6` | 154.2 / 141.3 | 186.5 / 179.6 | 4 worse, 6 neutral |
| thin | `VICTORY_THIN=1` | 148.2 | 182.8 | drop |
| viewask | `VICTORY_VIEW_ASK=1` | 144.3 | 185.5 | drop |
| steps0 / steps4 | `VICTORY_CARD_STEPS=0/4` | 169.3 / 170.3 | 202.4 / 206.5 | drop; 2 is right |
| upq / askearly0 | `VICTORY_UP_QUEUE=1` / `ASK_EARLY=0` | 141.1 / 141.1 | 188.3 / 179.7 | neutral |
| indirect | `VICTORY_INDIRECT_BATCH=2`, `_WINDOW=1` | 138.8 | 172.8 | **rejected**: one black frame |
| spin | `VICTORY_WIDE_SPIN=100` | 141.0 | 179.7 | neutral |

Validations of the winning set with `tools/linux-sweep/run.sh`:

| set | duration | median | p95 | p99 | faults | non-blank |
|---|---|---|---|---|---|---|
| without `TEXTURE_NO_WAIT` | 660 s | 140.9 | 173.9 | 215.3 | 0 | 518/525 |
| final (all nine) | 660 s | **135.7** | 176.7 | 207.8 | 0 | 534/541 |

Both PASS, 0 crashes, 0 black-frame warnings. The final set is in
`run.sh`'s play defaults.

## Where the remaining time is

Final set, per frame (medians of the layer's own lines):

| | ms |
|---|---|
| frame | 136 |
| preparing (submitting thread) | 110.9 |
| — copies in the card's memory | 40.3 over ~92 MB |
| — list steps | 52.7 (refresh flushes 46) |
| — textures | 7.6 |
| write-watch askings | 44.0 (428 refused askings a frame) |
| copy-back | 25.7 |
| GPU wait | 3.0 |

The card is idle: the submitting thread is the wall, and its work is
page-granular memory syncing:

- 6,305 pages refreshed a frame, 5,361 of them found to copy nothing.
- ~43,000 tiny up-ranges for 26 of the ~92 MB, ~600 B each.
- 428 askings a frame that the kernel refuses (view memory), each taking
  Wine's process-wide mapping lock.

50 ms (20 fps) would need all three of those to fall by roughly 3×. No
switch does: each moved 1–9 ms, and the ones that touch the mechanism
directly (`VIEW_ASK`, `SEND_CHANGED=0`, `JOIN_PARTS=8`, `UP_QUEUE=1`) were
neutral or worse.

## What would move it (code, not switches)

1. **Whole-page sends where no shader wrote the page.** The 43,000 up-ranges
   exist because only changed dwords are sent. A page the GPU never wrote
   can be sent as one 4 KiB copy; the layer already tracks which card
   pieces shaders wrote (`pieces compared on the card`, `fetched`). This is
   the largest single cut available (~40 ms of copies).
2. **Skip refreshes that last time found nothing.** 5,361 of 6,305 pages
   copy nothing every frame; a per-page "unchanged since last compare"
   counter would take most of the 46 ms flush away. Must be bounded (the
   title can write the same value back).
3. **Compare on the card.** 317 hash and 95 compare passes a frame run on
   the host; moving them to compute passes would trade 10–20 ms of submit
   thread for GPU time that is currently idle.
4. **Native memory calls (`victory_mem.so`, ported).** Measured neutral
   here: our Proton already carries the rbtree wineserver, so direct pages
   remove little, and native scan's kernel askings cost what
   `GetWriteWatch`'s refusals cost. It stays opt-in and off.
5. **Nothing in the title's own rendering.** At scale 0.667 the GPU floor is
   ~3 ms of wait; raising or lowering the scale does not move the CPU wall.

## Reproduce

```sh
# reset the slot to the fixed save, then
SWEEP_LABEL=arm SWEEP_DURATION=480 SWEEP_EXE=<diag exe> \
SWEEP_EXTRA=$'set VICTORY_RENDER_SCALE=0.667\nset VICTORY_RELAY_COPY=1\n...' \
  ./tools/linux-sweep/run.sh
```

`tools/linux-sweep/perf.py` reports the window medians; the per-line
breakdown above comes from parsing the same `app.log` (`preparing per frame`,
`asking about title memory`, `host copies in the card's memory`, `landing per
frame`).

---

# Round 2 (29 Nov): 135.7 -> 108.8 ms

Three switches earned a place in the play defaults, each by an interleaved
A/B with agreeing controls and a correct picture:

| switch | result | evidence |
|---|---|---|
| `VICTORY_WC_NO_BACK=1` | **-4.6 ms** | controls 171.4 / 170.6 (0.8 ms), ported 166.0; copy-back left on the card |
| `VICTORY_PORT_CONSTANTS=1` | **-6.3 ms** | controls 138.3 / 137.0 (1.3 ms), ported 131.3, p95 167.5; 185 MB in place, copies 86.7 -> 64.9 MB |
| `VICTORY_ASK_QUIET=30` | **-15.7 ms** | controls 129.9 / 129.6 (0.3 ms), ports 109.9 / 116.2, alone 112.8 / 117.2; ~4,360 ranges/frame answered from the journal |

Confirmation of the merged defaults, 420 s, fixed save: **108.8 ms median**
(75 windows), p95 162.8, 8.6 fps, PASS, 0 faults. From the 157.7 ms start
that is -48.9 ms (-31%).

The wall moved: at 7,321 draws the last window is 116.4 ms with preparing
**71.4** (copies 41.1 ms / 59.9 MB, textures 9.7), copy-back **31.5 / 11.9 MB**,
GPU 6.5, and the asking line down to **18.5 ms**. The top stall is now
**"the relay per frame"**; the copy volume and the relay are the next levers.

## Round 2 dead ends (all measured, none merged)

| avenue | result | why |
|---|---|---|
| `SOFT_VIEWS=copies` | 137.7 vs 135.4 controls (+2.3) | mechanism verified (kernel ask 21.5 -> 5.9 ms, 46k views soft) but the ~400 refused askings are guard-held memory, untouched |
| `TEXBACK_ASYNC=1` | 136.5 vs 135.3 (+1.2) | offload works (2 ms/frame moved); the mapping-lock waits it targets do not exist here |
| `GPU_BACK_MAX_KB=1024` | dropped | mechanism verified (copy-back 11 -> 1.3 MB) but medians drift-dominated (controls 13 ms apart, ports 58 ms apart) and `preparing` rose 34 ms |
| `HEAP_SYNC_AT_SUBMIT` | already present | it is renderer port #7, `VICTORY_PORT_JOURNAL`; the agent's diff was only an alias |
| `TABLE_MEMO`+`NAMED_ONLY`+`QUEUE_MARKS` | 114.0 vs 129.75 (-0.5 mean) | port faithful (84.9% memo hits, 21k lock takes spared), but table work is no longer on the critical path |
| `VICTORY_TILED` | not tested | pairs with `GPU_BACK_MAX_KB`; deferred |

## The Scarlet-FPS reference was not a reference

Scarlet-FPS (Yaekai 3070 base + VIctory-NVIDIA lighting) reported 75-83 ms
here, but never at our workload:

- matched save and keys, interleaved: ours **138.2 / 138.2 ms** at 6,504 draws,
  PASS; Scarlet **82.8 ms at 4,142 draws**, every world capture **black**
  (0.4 luminance, 345 black-frame warnings), DARK_SCREEN FAIL;
- with diagnostics off it has no captures, so its 75 ms windows (2.5-3.4k
  draws) cannot be checked for picture or matched for scene;
- its only ~6.7k-draw window (89.3 ms) was during shader compilation.

Verdict: no proven speed difference to mine; its two clean exports were
`WC_NO_BACK` and the renderer-port idea, both now in our tree.

## Measurement method (the hard lesson)

The machine drifts by up to 60 ms between arms (`gb-port1` 184.8 vs
`gb-port2` 127.15 on identical configuration and draws; `sv-b1` 205.9 during
a clippy gate vs 133.8 quiet). Therefore:

1. One fixed save (`GTA6SAVES/Manual Save`), reset before every arm.
2. **Interleaved** arms (control -> port -> control -> port), 300-420 s each,
   in one uninterrupted quiet stretch; no builds or other games.
3. Controls must agree within ~10 ms, and the port mean must beat them by
   >10 ms; otherwise "no verdict".
4. PASS with captures, 0 faults; a black picture voids the numbers.
5. A single-shot A/B across hours is not evidence — that produced every
   false "win" and "loss" earlier in the day.

## Round 3: the Series S profile (-23.3 ms)

Under "50 ms at any cost", the console profile itself was measured. Interleaved
A/B/A on the fixed save, 420 s arms, same defaults:

| arm | median | p95 |
|---|---|---|
| Series X control A | 126.3 | 157.9 |
| **Series S** | **104.7** | **144.7** |
| Series X control B | 129.7 | 164.2 |

Controls agree to 3.4 ms; the profile is worth **-23.3 ms** and costs Series X's
picture quality (the title runs its Series S assets and resolution). `run.sh`
now defaults `VICTORY_CONSOLE=series-s`; set `VICTORY_CONSOLE=series-x` to
restore the higher-quality profile. All arms PASS with correct captures.

With it, the play profile is **104.7 ms (9.5 fps)**. The 50 ms target still
needs ~55 ms, which no switch provides: it is the structural copy/refresh model.
