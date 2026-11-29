# Switches

Generated from the Rust sources by `tools/docs-switches.py`; do not edit by
hand. Every `VICTORY_*` name the layer reads is listed here, with the file
and line that reads it. Defaults are the expression at that line: a switch
written `=1` is off unless set, one written `is_none_or(|v| v != "0")` is on
unless set to 0.

| switch | read in | what the code says |
|---|---|---|
| `VICTORY_AB` | `crates/victory-gpu/src/ab.rs:26` | `ASKED.get_or_init(\|\| parse(&std::env::var("VICTORY_AB").ok()?)).as_ref()` |
| `VICTORY_ABSENT_CACHE` | `crates/victory-gpu/src/watch.rs:3669` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_ABSENT_CACHE").is_some_and(\|v\| v == "1"))` |
| `VICTORY_ALIAS_COPY` | `crates/victory-gpu/src/resource.rs:1512` | `\|\| !*ON.get_or_init(\|\| std::env::var_os("VICTORY_ALIAS_COPY").is_none_or(\|v\| v != "0"))` |
| `VICTORY_AMBIENT` | `crates/victory-gpu/src/ambient.rs:97` | `*SET.get_or_init(\|\| parse(&std::env::var("VICTORY_AMBIENT").unwrap_or_default()))` |
| `VICTORY_AMBIENT_AIR` | `crates/victory-gpu/src/ambient.rs:110` | `let set = std::env::var("VICTORY_AMBIENT_AIR").unwrap_or_default();` |
| `VICTORY_AMBIENT_SETTLE` | `crates/victory-gpu/src/ambient.rs:136` | `let set = std::env::var("VICTORY_AMBIENT_SETTLE").unwrap_or_else(\|_\| "250,3".to_owned());` |
| `VICTORY_AMBIENT_SHADE` | `crates/victory-gpu/src/ambient.rs:191` | `let set = std::env::var("VICTORY_AMBIENT_SHADE").unwrap_or_default();` |
| `VICTORY_ARM_SPAN` | `crates/victory-gpu/src/watch.rs:3412` | `if let Some(on) = crate::ab::pick("VICTORY_ARM_SPAN") {` |
| `VICTORY_ASK_EARLY` | `crates/victory-gpu/src/watch.rs:1004` | `let ms = match std::env::var("VICTORY_ASK_EARLY") {` |
| `VICTORY_ASK_NORESET` | `crates/victory-gpu/src/watch.rs:641` | `if let Some(on) = crate::ab::pick("VICTORY_ASK_NORESET") {` |
| `VICTORY_ASK_ONCE` | `crates/victory-gpu/src/watch.rs:1133` | On by default since run 81 (with card buffers: 375-450 ms a frame against 573-647, the picture unchanged over four minutes); `VICTORY_ASK_ONCE=0` asks per range, as before. |
| `VICTORY_ASK_QUIET` | `crates/victory-gpu/src/watch.rs:1158` | `if let Some(on) = crate::ab::pick("VICTORY_ASK_QUIET") {` |
| `VICTORY_ASK_QUIET_GAP_MB` | `crates/victory-gpu/src/watch.rs:1182` | `*GAP.get_or_init(\|\| std::env::var("VICTORY_ASK_QUIET_GAP_MB").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(32))` |
| `VICTORY_ASK_SPREAD` | `crates/victory-gpu/src/watch.rs:670` | `if let Some(on) = crate::ab::pick("VICTORY_ASK_SPREAD") {` |
| `VICTORY_ASYNC_SUBMIT` | `crates/victory-gpu/src/queue/behind.rs:740` | `if let Some(on) = crate::ab::pick("VICTORY_ASYNC_SUBMIT") {` |
| `VICTORY_AUDIO_CAPTURE` | `crates/victory-hle/src/modules/audio/capture.rs:69` | `if std::env::var_os("VICTORY_AUDIO_CAPTURE").is_some()` |
| `VICTORY_BAKE_EXACT` | `crates/victory-gpu/src/draw.rs:198` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_BAKE_EXACT").is_none_or(\|v\| v != "0"))` |
| `VICTORY_BARRIER_TEST` | `crates/victory-gpu/src/copystat.rs:321` | `*TEST.get_or_init(\|\| match std::env::var("VICTORY_BARRIER_TEST").as_deref() {` |
| `VICTORY_BCPACK_CASES` | `crates/victory-formats/src/bcpack.rs:1577` | `let cases = std::env::var_os("VICTORY_BCPACK_CASES").expect("VICTORY_BCPACK_CASES");` |
| `VICTORY_BCPACK_TABLES` | `crates/victory-formats/src/bcpack.rs:1576` | `let tables = std::env::var_os("VICTORY_BCPACK_TABLES").expect("VICTORY_BCPACK_TABLES");` |
| `VICTORY_BENCH_CS` | `crates/victory-gpu/src/indirect.rs:974` | `let other = std::env::var("VICTORY_BENCH_CS").ok().map(\|f\| std::fs::read_to_string(f).unwrap());` |
| `VICTORY_BENCH_FILE` | `crates/victory-gpu/src/texture.rs:2417` | `if let Some(file) = std::env::var_os("VICTORY_BENCH_FILE") {` |
| `VICTORY_BENCH_HOLES` | `crates/victory-gpu/src/host.rs:11206` | `VICTORY_BENCH_HOLES=0`: views without holes. |
| `VICTORY_BENCH_N` | `crates/victory-gpu/src/indirect.rs:1776` | `let times: u32 = std::env::var("VICTORY_BENCH_N").ok().and_then(\|v\| v.parse().ok()).unwrap_or(3);` |
| `VICTORY_BENCH_S` | `crates/victory-gpu/src/indirect.rs:1199` | `let seconds = std::env::var("VICTORY_BENCH_S").ok().and_then(\|v\| v.parse().ok()).unwrap_or(5u64);` |
| `VICTORY_BENCH_THREADS` | `crates/victory-gpu/src/indirect.rs:1910` | `let threads: usize = std::env::var("VICTORY_BENCH_THREADS").ok().and_then(\|v\| v.parse().ok()).unwrap_or(4);` |
| `VICTORY_BENCH_WARP` | `crates/victory-gpu/src/indirect.rs:1026` | `let Some(mut gpu) = WarpHarness::on(std::env::var_os("VICTORY_BENCH_WARP").is_some()) else {` |
| `VICTORY_BIND_CACHE` | `crates/victory-gpu/src/draw.rs:1183` | `if *CACHE.get_or_init(\|\| std::env::var("VICTORY_BIND_CACHE").map_or(true, \|v\| v != "0"))` |
| `VICTORY_BLOCK_WAY` | `crates/victory-gpu/src/indirect.rs:1773` | `if let Ok(way) = std::env::var("VICTORY_BLOCK_WAY") {` |
| `VICTORY_BOOK` | `crates/victory-gpu/src/book.rs:77` | `std::env::var_os("VICTORY_BOOK").is_none_or(\|v\| v != "0")` |
| `VICTORY_BURY_LAG` | `crates/victory-gpu/src/host.rs:613` | `std::env::var("VICTORY_BURY_LAG").ok().and_then(\|v\| v.parse().ok()).unwrap_or(default)` |
| `VICTORY_BVH_BOUNDS` | `crates/victory-shader/src/emit/mod.rs:201` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_BVH_BOUNDS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_BVH_BUILDER` | `crates/victory-gpu/src/pipeline.rs:341` | `if !*ALLOWED.get_or_init(\|\| std::env::var_os("VICTORY_BVH_BUILDER").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_BVH_FENCES` | `crates/victory-shader/src/emit/mod.rs:192` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_BVH_FENCES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_BVH_QUARANTINE` | `crates/victory-gpu/src/pipeline.rs:315` | `is_builder(this) && *ON.get_or_init(\|\| std::env::var_os("VICTORY_BVH_QUARANTINE").is_some_and(\|v\| v == "1"))` |
| `VICTORY_BVH_SIZES_WAIT` | `crates/victory-gpu/src/memory.rs:819` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_BVH_SIZES_WAIT").is_some_and(\|v\| v == "1"))` |
| `VICTORY_BVH_TRACE` | `crates/victory-gpu/src/memory.rs:1091` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_BVH_TRACE").is_some_and(\|v\| v == "1"))` |
| `VICTORY_CACHE_CORES` | `crates/victory-gpu/src/cores.rs:106` | `if let Some(on) = crate::ab::pick("VICTORY_CACHE_CORES") {` |
| `VICTORY_CAPTURE` | `crates/victory-gpu/src/capture.rs:15` | `.get_or_init(\|\| std::env::var_os("VICTORY_CAPTURE").map(PathBuf::from))` |
| `VICTORY_CAPTURE_FRAMES` | `crates/victory-gpu/src/capture.rs:25` | `let list = std::env::var("VICTORY_CAPTURE_FRAMES").unwrap_or_default();` |
| `VICTORY_CAPTURE_WORLD` | `crates/victory-gpu/src/capture.rs:120` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CAPTURE_WORLD").is_some())` |
| `VICTORY_CAPTURE_WORLD_ALSO` | `crates/victory-gpu/src/capture.rs:43` | `let list = std::env::var("VICTORY_CAPTURE_WORLD_ALSO").unwrap_or_default();` |
| `VICTORY_CARD_ACCOUNTING` | `crates/victory-gpu/src/draw.rs:2193` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_CARD_ACCOUNTING").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_CARD_ALL` | `crates/victory-gpu/src/host/upcheck.rs:954` | `each_reads_its_own(256 << 10, 0x8888, std::env::var_os("VICTORY_CARD_ALL").is_some_and(\|v\| v == "1"));` |
| `VICTORY_CARD_AWAKE` | `crates/victory-gpu/src/host/awake.rs:66` | `*MODE.get_or_init(\|\| match std::env::var("VICTORY_CARD_AWAKE").as_deref() {` |
| `VICTORY_CARD_BUFFERS` | `crates/victory-gpu/src/shadow.rs:170` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CARD_BUFFERS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_CARD_BUFFERS_MB` | `crates/victory-gpu/src/shadow.rs:323` | `env_mb("VICTORY_CARD_BUFFERS_MB"),` |
| `VICTORY_CARD_BUFFERS_MIN_KB` | `crates/victory-gpu/src/shadow.rs:330` | `VICTORY_CARD_BUFFERS_MIN_KB` (after fxceless c36971b2) says the least size in KiB, so that it can go under 1 MiB: 64 is every title buffer. Copies under 1 MiB are nearly all there are and few bytes; in the PC's memory e |
| `VICTORY_CARD_BUFFERS_MIN_MB` | `crates/victory-gpu/src/shadow.rs:322` | `env_mb("VICTORY_CARD_BUFFERS_MIN_MB"),` |
| `VICTORY_CARD_HASH_LEN` | `crates/victory-gpu/src/shadow.rs:4731` | `if *OWN.get_or_init(\|\| std::env::var_os("VICTORY_CARD_HASH_LEN").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_CARD_REHASH_RUNS` | `crates/victory-gpu/src/host.rs:2320` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CARD_REHASH_RUNS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_CARD_ROOM_FOR_BUFFERS` | `crates/victory-gpu/src/shadow.rs:396` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CARD_ROOM_FOR_BUFFERS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_CARD_ROOM_FOR_TARGETS_MB` | `crates/victory-gpu/src/resource.rs:1829` | `std::env::var("VICTORY_CARD_ROOM_FOR_TARGETS_MB")` |
| `VICTORY_CARD_SPANS` | `crates/victory-gpu/src/host/spans.rs:69` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CARD_SPANS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_CARD_STEPS` | `crates/victory-gpu/src/host/card_steps.rs:79` | `*STAGE.get_or_init(\|\| match std::env::var("VICTORY_CARD_STEPS").ok().as_deref() {` |
| `VICTORY_CARD_WINDOWS_MB` | `crates/victory-gpu/src/shadow.rs:571` | `std::env::var("VICTORY_CARD_WINDOWS_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(0) << 20` |
| `VICTORY_CLZERO_ASK` | `crates/victory-loader/src/console_insn.rs:28` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_CLZERO_ASK").is_none_or(\|v\| v != "1"))` |
| `VICTORY_COMMITTED_QUERY` | `crates/victory-gpu/src/texture.rs:1704` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_COMMITTED_QUERY").is_some_and(\|v\| v == "1"))` |
| `VICTORY_COMPILER_GUARD` | `crates/victory-gpu/src/pipeline/make.rs:167` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_COMPILER_GUARD").is_none_or(\|v\| v != "0"))` |
| `VICTORY_CONSOLE_DXC` | `crates/victory-shader/src/emit/diff_tests.rs:655` | `let console = PathBuf::from(std::env::var_os("VICTORY_CONSOLE_DXC")?);` |
| `VICTORY_COPIES_IN_PLACE` | `crates/victory-gpu/src/host/place.rs:43` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_COPIES_IN_PLACE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_COPY_ASK` | `crates/victory-gpu/src/host.rs:8839` | `&& *ASK.get_or_init(\|\| std::env::var_os("VICTORY_COPY_ASK").is_some_and(\|v\| v == "1"));` |
| `VICTORY_COPY_BESIDE` | `crates/victory-gpu/src/titlewrite.rs:70` | `asked_for!("VICTORY_COPY_BESIDE")` |
| `VICTORY_COPY_COMPARE` | `crates/victory-gpu/src/shadow.rs:6120` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_COPY_COMPARE").is_some_and(\|v\| v == "1"))` |
| `VICTORY_COPY_MODE` | `crates/victory-gpu/src/copystat.rs:181` | `*MODE.get_or_init(\|\| match std::env::var("VICTORY_COPY_MODE").as_deref() {` |
| `VICTORY_COPY_OVER_TITLE` | `crates/victory-gpu/src/list.rs:1118` | `let over = *OVER.get_or_init(\|\| match std::env::var("VICTORY_COPY_OVER_TITLE").as_deref() {` |
| `VICTORY_CRASH_SAVE` | `apps/victory/src/run.rs:281` | `let ranges = std::env::var("VICTORY_CRASH_SAVE").unwrap_or_default();` |
| `VICTORY_CUT_WAITS` | `crates/victory-gpu/src/queue.rs:113` | `waits() && split() && *ON.get_or_init(\|\| std::env::var_os("VICTORY_CUT_WAITS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_CUT_WRITES` | `crates/victory-gpu/src/list.rs:2212` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_CUT_WRITES").is_some_and(\|v\| v == "1"))` |
| `VICTORY_D3D12_ADAPTER` | `crates/victory-shader/src/emit/host.rs:108` | `let requested = std::env::var("VICTORY_D3D12_ADAPTER").unwrap_or_default();` |
| `VICTORY_D3D12_BACKGROUND` | `crates/victory-gpu/src/host.rs:1033` | `VICTORY_D3D12_BACKGROUND=0`: the runtime's background work (the driver compiling shaders again on the "D3D Background Thread"s, for minutes after pipelines were made or loaded) is switched off. An experiment: while thos |
| `VICTORY_D3D12_DEBUG` | `crates/victory-gpu/src/host.rs:963` | `let debug = cfg!(feature = "diagnostics") && crate::switch::on("VICTORY_D3D12_DEBUG");` |
| `VICTORY_D3D12_DRED` | `crates/victory-gpu/src/host.rs:1844` | `*ON.get_or_init(\|\| cfg!(feature = "diagnostics") && crate::switch::on("VICTORY_D3D12_DRED") && !dred_faults() && !dred_light())` |
| `VICTORY_D3D12_GBV` | `crates/victory-gpu/src/host.rs:974` | GPU-based validation (`VICTORY_D3D12_GBV`): out-of-range descriptor heap indices and the like become messages naming the command instead of page faults. Without state tracking (directly indexed textures are not transitio |
| `VICTORY_D3D12_WARP` | `crates/victory-gpu/src/host.rs:1012` | `if cfg!(feature = "diagnostics") && crate::switch::on("VICTORY_D3D12_WARP") {` |
| `VICTORY_DECLARE_ONCE` | `crates/victory-gpu/src/host.rs:4011` | `*ON.get_or_init(\|\| std::env::var("VICTORY_DECLARE_ONCE").map_or(true, \|v\| v != "0"))` |
| `VICTORY_DEPTH_TWINS` | `crates/victory-gpu/src/resource.rs:469` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_DEPTH_TWINS").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_DESC_WHY` | `crates/victory-shader/src/emit/lower.rs:7088` | `if std::env::var_os("VICTORY_DESC_WHY").is_some() {` |
| `VICTORY_DIFF_ONLY` | `crates/victory-shader/src/emit/diff_tests.rs:778` | `let only = std::env::var("VICTORY_DIFF_ONLY").ok();` |
| `VICTORY_DIRECT_WRITES` | `crates/victory-gpu/src/host.rs:9030` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_DIRECT_WRITES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_DISPLAY_MODE` | `crates/victory-gpu/src/dxgi.rs:238` | `let asked = std::env::var("VICTORY_DISPLAY_MODE").ok().and_then(\|v\| {` |
| `VICTORY_DISPLAY_PROFILE_TEST_IMAGE` | `apps/victory/src/fsr_4k.rs:163` | `let Some(path) = std::env::var_os("VICTORY_DISPLAY_PROFILE_TEST_IMAGE") else {` |
| `VICTORY_DSTORAGE_HALF` | `crates/victory-hle/src/modules/dstorage.rs:1304` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_DSTORAGE_HALF").is_some_and(\|v\| v == "1"))` |
| `VICTORY_DSTORAGE_IO` | `crates/victory-hle/src/modules/dstorage.rs:300` | `let io = match std::env::var("VICTORY_DSTORAGE_IO").as_deref().map(str::trim) {` |
| `VICTORY_DSTORAGE_LOG` | `crates/victory-hle/src/modules/dstorage.rs:714` | `let path = std::env::var_os("VICTORY_DSTORAGE_LOG")?;` |
| `VICTORY_DSTORAGE_RETRIES` | `crates/victory-hle/src/modules/dstorage.rs:1666` | `std::env::var("VICTORY_DSTORAGE_RETRIES").ok().and_then(\|v\| v.parse().ok()).unwrap_or(12)` |
| `VICTORY_DSTORAGE_STAGING_MB` | `crates/victory-hle/src/modules/dstorage.rs:238` | `std::env::var("VICTORY_DSTORAGE_STAGING_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(0)` |
| `VICTORY_DSTORAGE_TRACE` | `crates/victory-hle/src/modules/dstorage.rs:1056` | `std::env::var("VICTORY_DSTORAGE_TRACE").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(0)` |
| `VICTORY_DUMP_MATCH` | `apps/victory/src/translate.rs:539` | `VICTORY_DUMP_MATCH=<dir>;<text>\|<text>...`: the containers whose line holds one of the texts (a name, `#hash`), as the title has them. |
| `VICTORY_DUMP_TARGETS` | `crates/victory-gpu/src/capture.rs:361` | `*ON.get_or_init(\|\| folder().is_some() && crate::switch::on("VICTORY_DUMP_TARGETS"))` |
| `VICTORY_DXIL` | `crates/victory-shader/src/emit/validator.rs:122` | `if let Some(p) = std::env::var_os("VICTORY_DXIL") {` |
| `VICTORY_DYNAMIC_SLOTS` | `crates/victory-gpu/src/descriptor/host.rs:1694` | `std::env::var("VICTORY_DYNAMIC_SLOTS")` |
| `VICTORY_EARLY_ALL` | `crates/victory-gpu/src/pipeline/library.rs:795` | `if *ALL.get_or_init(\|\| std::env::var_os("VICTORY_EARLY_ALL").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_EFFICIENCY_MODE` | `crates/victory-hle/src/runtime.rs:251` | Also: the system does not run this process at reduced speed (its "efficiency mode": lower clock, the slow cores of a hybrid processor) when its window is not the one in front, as while its owner works in another window o |
| `VICTORY_EMIT_DUMP` | `crates/victory-shader/src/emit/diff_tests.rs:793` | `if let Ok(out) = std::env::var("VICTORY_EMIT_DUMP") {` |
| `VICTORY_EXACT_BACK` | `crates/victory-gpu/src/shadow.rs:2253` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_EXACT_BACK").is_none_or(\|v\| v != "0"))` |
| `VICTORY_EXIT_CHILD` | `crates/victory-loader/src/threads.rs:419` | `if std::env::var_os("VICTORY_EXIT_CHILD").is_none() {` |
| `VICTORY_F16_NEAREST` | `crates/victory-shader/src/emit/lower.rs:1498` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_F16_NEAREST").is_some_and(\|v\| v == "1"))` |
| `VICTORY_FAIL_DUMP` | `apps/victory/src/translate.rs:568` | `VICTORY_FAIL_DUMP=<dir>`: the first 3 containers of each failure reason, as the title has them (`.cdxil`), to work on a translator gap offline |
| `VICTORY_FALLBACK_HEAPS` | `crates/victory-gpu/src/host.rs:386` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_FALLBACK_HEAPS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_FAST_CORES` | `crates/victory-gpu/src/cores.rs:225` | `*STAGE.get_or_init(\|\| std::env::var("VICTORY_FAST_CORES").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(2))` |
| `VICTORY_FAULT_BOOK` | `crates/victory-gpu/src/faultbook.rs:87` | `let file = std::env::var("VICTORY_FAULT_BOOK").ok().filter(\|f\| !f.is_empty())?;` |
| `VICTORY_FAULT_BOOK_AT` | `crates/victory-gpu/src/faultbook.rs:88` | `let times = std::env::var("VICTORY_FAULT_BOOK_AT").unwrap_or_else(\|_\| "150,210,270".into());` |
| `VICTORY_FETCH_CHECK` | `crates/victory-gpu/src/host/torn.rs:35` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_FETCH_CHECK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_FFX_SCALE` | `crates/victory-loader/src/resolution.rs:84` | `let spec = std::env::var("VICTORY_FFX_SCALE").ok()?;` |
| `VICTORY_FIDELITYFX_DIR` | `crates/victory-hle/tests/fidelityfx.rs:159` | `let Some(dir) = std::env::var_os("VICTORY_FIDELITYFX_DIR") else {` |
| `VICTORY_FILL_TITLE` | `crates/victory-gpu/src/host.rs:2989` | `let mode = *MODE.get_or_init(\|\| match std::env::var("VICTORY_FILL_TITLE").ok().as_deref() {` |
| `VICTORY_FIRSTLANE_OWN` | `crates/victory-shader/src/emit/lower.rs:9505` | `if *OWN.get_or_init(\|\| std::env::var_os("VICTORY_FIRSTLANE_OWN").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_FIRST_HALF` | `crates/victory-shader/src/emit/lower.rs:2079` | `if FIRST_HALF_PAIRS.get() && std::env::var_os("VICTORY_FIRST_HALF").is_none_or(\|v\| v != "0") {` |
| `VICTORY_FRAME_INTERVAL_MS` | `crates/victory-gpu/src/frame.rs:44` | `let spec = std::env::var("VICTORY_FRAME_INTERVAL_MS").ok()?;` |
| `VICTORY_FSR_4K` | `apps/victory/src/fsr_4k.rs:18` | `match std::env::var("VICTORY_FSR_4K") {` |
| `VICTORY_FSR_TEST_PRESET` | `crates/victory-hle/tests/fidelityfx.rs:282` | `let render = match std::env::var("VICTORY_FSR_TEST_PRESET").as_deref() {` |
| `VICTORY_FULL_CARD_PASS` | `crates/victory-gpu/src/draw.rs:763` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_FULL_CARD_PASS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_GPU_LOAD_MS` | `crates/victory-gpu/src/queue.rs:874` | `let ms = std::env::var("VICTORY_GPU_LOAD_MS").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(0);` |
| `VICTORY_GPU_TIMING` | `crates/victory-gpu/src/host.rs:1923` | `*ON.get_or_init(\|\| crate::switch::on("VICTORY_GPU_TIMING"))` |
| `VICTORY_GROUP_SYNC` | `crates/victory-shader/src/emit/mod.rs:180` | `*MODE.get_or_init(\|\| match std::env::var("VICTORY_GROUP_SYNC").ok().as_deref().map(str::trim) {` |
| `VICTORY_GUARD_ASK` | `crates/victory-gpu/src/watch.rs:3115` | `let known = !*ASK.get_or_init(\|\| std::env::var_os("VICTORY_GUARD_ASK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_GUARD_HOLES` | `crates/victory-gpu/src/watch.rs:3356` | `let holes = *HOLES.get_or_init(\|\| std::env::var_os("VICTORY_GUARD_HOLES").is_none_or(\|v\| v != "0"));` |
| `VICTORY_GUARD_HOT` | `crates/victory-gpu/src/watch.rs:2785` | `if crate::ab::pick("VICTORY_GUARD_HOT") == Some(false) {` |
| `VICTORY_GUARD_REST` | `crates/victory-gpu/src/watch.rs:2720` | `std::env::var("VICTORY_GUARD_REST").ok().and_then(\|v\| v.trim().parse().ok()).filter(\|us\| *us > 1).unwrap_or(3000)` |
| `VICTORY_HEAP_PASS_ASIDE` | `crates/victory-gpu/src/host/aside.rs:47` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_PASS_ASIDE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HEAP_RECHECK` | `crates/victory-gpu/src/draw.rs:778` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_RECHECK").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HEAP_RECHECK_FOREVER` | `crates/victory-gpu/src/draw.rs:740` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_RECHECK_FOREVER").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HEAP_SPREAD` | `crates/victory-gpu/src/draw.rs:595` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_SPREAD").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HEAP_SYNC` | `crates/victory-gpu/src/descriptor/host.rs:3376` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_SYNC").is_none_or(\|v\| v != "all"))` |
| `VICTORY_HEAP_SYNC_ASIDE` | `crates/victory-gpu/src/descriptor.rs:185` | `*ON.get_or_init(\|\| sync_on() && std::env::var_os("VICTORY_HEAP_SYNC_ASIDE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HEAP_SYNC_EARLY` | `crates/victory-gpu/src/descriptor.rs:197` | `let ms = std::env::var("VICTORY_HEAP_SYNC_EARLY").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(4u64);` |
| `VICTORY_HEAP_TEXTURES` | `crates/victory-gpu/src/draw.rs:2274` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_HEAP_TEXTURES").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_HELD_LEVELS` | `crates/victory-gpu/src/resource.rs:1254` | `std::env::var_os("VICTORY_HELD_LEVELS").is_none_or(\|v\| v != "0") && !crate::tiles::wanted()` |
| `VICTORY_HELPER_OWN` | `crates/victory-shader/src/emit/mod.rs:157` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_HELPER_OWN").is_none_or(\|v\| v != "0"))` |
| `VICTORY_HOST_MAX_WAVE` | `apps/victory/src/main.rs:234` | `std::env::var_os("VICTORY_HOST_MAX_WAVE").as_deref(),` |
| `VICTORY_HOST_RDNA` | `apps/victory/src/translate.rs:275` | `VICTORY_HOST_RDNA=1`: as for an AMD RDNA card (`VICTORY_RDNA_FLOAT`). |
| `VICTORY_HOST_WAVE` | `apps/victory/src/main.rs:233` | `std::env::var_os("VICTORY_HOST_WAVE").as_deref(),` |
| `VICTORY_IMAGE_WATCH` | `crates/victory-hle/src/image_watch.rs:51` | `let Ok(text) = std::env::var("VICTORY_IMAGE_WATCH") else {` |
| `VICTORY_INDIRECT_BATCH` | `crates/victory-gpu/src/draw.rs:340` | `*ON.get_or_init(\|\| match std::env::var("VICTORY_INDIRECT_BATCH").as_deref() {` |
| `VICTORY_INDIRECT_CARD_BUDGET` | `crates/victory-gpu/src/host.rs:1914` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_INDIRECT_CARD_BUDGET").is_none_or(\|v\| v != "0"))` |
| `VICTORY_INDIRECT_REST` | `crates/victory-gpu/src/indirect.rs:303` | `u32::from(std::env::var("VICTORY_INDIRECT_REST").map_or(true, \|v\| v != "0"))` |
| `VICTORY_INDIRECT_WIDE` | `crates/victory-gpu/src/indirect.rs:280` | `let on = std::env::var_os("VICTORY_INDIRECT_WIDE").is_none_or(\|v\| v != "0");` |
| `VICTORY_INDIRECT_WINDOW` | `crates/victory-gpu/src/draw.rs:308` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_INDIRECT_WINDOW").is_some_and(\|v\| v == "1"))` |
| `VICTORY_INPLACE` | `crates/victory-gpu/src/inplace.rs:89` | `*LEVEL.get_or_init(\|\| std::env::var("VICTORY_INPLACE").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(0))` |
| `VICTORY_INPLACE_MB` | `crates/victory-gpu/src/inplace.rs:97` | `*MOST.get_or_init(\|\| std::env::var("VICTORY_INPLACE_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(4096) << 20)` |
| `VICTORY_INPLACE_PROBE` | `crates/victory-gpu/src/inplace.rs:62` | `*LEVEL.get_or_init(\|\| std::env::var("VICTORY_INPLACE_PROBE").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(0))` |
| `VICTORY_INPLACE_PROBE_MB` | `crates/victory-gpu/src/inplace.rs:1280` | `let mb = std::env::var("VICTORY_INPLACE_PROBE_MB").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(64usize);` |
| `VICTORY_JOIN_BARRIERS` | `crates/victory-gpu/src/host/rec.rs:24` | `if let Some(on) = crate::ab::pick("VICTORY_JOIN_BARRIERS") {` |
| `VICTORY_JOIN_COPIES` | `crates/victory-gpu/src/host.rs:3987` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_JOIN_COPIES").is_some_and(\|v\| v == "1"))` |
| `VICTORY_JOIN_PARTS` | `crates/victory-gpu/src/host.rs:3290` | `if let Some(on) = crate::ab::pick("VICTORY_JOIN_PARTS") {` |
| `VICTORY_KBM_GTA` | `crates/victory-hle/src/modules/gameinput.rs:143` | `LazyLock::new(\|\| std::env::var("VICTORY_KBM_GTA").is_ok_and(\|v\| parse_env_flag(&v)));` |
| `VICTORY_KEEP_FREED` | `crates/victory-gpu/src/host.rs:391` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_KEEP_FREED").is_none_or(\|v\| v != "0"))` |
| `VICTORY_KEEP_SHOWN` | `crates/victory-gpu/src/descriptor/host.rs:4840` | `if let Some(on) = crate::ab::pick("VICTORY_KEEP_SHOWN") {` |
| `VICTORY_KEEP_SNAPSHOTS` | `crates/victory-gpu/src/shadow.rs:2805` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_KEEP_SNAPSHOTS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_KEEP_SNAPSHOTS_MB` | `crates/victory-gpu/src/shadow.rs:2816` | `std::env::var("VICTORY_KEEP_SNAPSHOTS_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(256) << 20` |
| `VICTORY_KEEP_VIEWS` | `crates/victory-gpu/src/descriptor/host.rs:4768` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_KEEP_VIEWS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_KEYS` | `crates/victory-hle/src/modules/gameinput.rs:1645` | `let list = std::env::var("VICTORY_KEYS").unwrap_or_default();` |
| `VICTORY_KNOWN_HOLES` | `crates/victory-gpu/src/watch.rs:2407` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_KNOWN_HOLES").is_none_or(\|v\| v != "0") && light())` |
| `VICTORY_LAND` | `crates/victory-gpu/src/land.rs:46` | `std::env::var_os("VICTORY_LAND").is_none_or(\|v\| v != "0") && crate::safecopy::on() && crate::shadow::exact_back()` |
| `VICTORY_LAND_ANYTIME` | `crates/victory-gpu/src/land.rs:475` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAND_ANYTIME").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LAND_BESIDE` | `crates/victory-gpu/src/land.rs:62` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAND_BESIDE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LAND_SKIP` | `crates/victory-gpu/src/land.rs:69` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAND_SKIP").is_some_and(\|v\| v == "1"))` |
| `VICTORY_LAND_TAKEN` | `crates/victory-gpu/src/land.rs:511` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAND_TAKEN").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LAND_THREADS` | `crates/victory-gpu/src/land.rs:54` | `let asked = std::env::var("VICTORY_LAND_THREADS").ok().and_then(\|v\| v.trim().parse().ok());` |
| `VICTORY_LANE_CORE` | `crates/victory-gpu/src/cores.rs:169` | `if let Some(on) = crate::ab::pick("VICTORY_LANE_CORE") {` |
| `VICTORY_LATE_WAIT` | `crates/victory-gpu/src/host.rs:2555` | `match std::env::var("VICTORY_LATE_WAIT").as_deref() {` |
| `VICTORY_LATE_WAITS` | `crates/victory-gpu/src/frame.rs:183` | `if !*SLEEP.get_or_init(\|\| std::env::var_os("VICTORY_LATE_WAITS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_LATE_WAIT_LISTS` | `crates/victory-gpu/src/host.rs:2781` | `std::env::var("VICTORY_LATE_WAIT_LISTS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(256).max(1)` |
| `VICTORY_LATE_WAIT_WRITES` | `crates/victory-gpu/src/host.rs:2791` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LATE_WAIT_WRITES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LAZY_PRELUDE` | `crates/victory-gpu/src/host.rs:1401` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAZY_PRELUDE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LAZY_TEXTURES` | `crates/victory-gpu/src/resource.rs:1578` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LAZY_TEXTURES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LDS_FLAGS` | `crates/victory-shader/src/emit/lower.rs:1132` | `let flags_on = std::env::var_os("VICTORY_LDS_FLAGS").is_none_or(\|v\| v != "0");` |
| `VICTORY_LENT_HEAP` | `crates/victory-gpu/src/descriptor.rs:833` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_LENT_HEAP").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_LEVELS_MIN_KB` | `crates/victory-gpu/src/tiles.rs:120` | `*BYTES.get_or_init(\|\| parse_floor(std::env::var("VICTORY_LEVELS_MIN_KB").ok().as_deref()))` |
| `VICTORY_LEVELS_ON_DEMAND` | `crates/victory-gpu/src/tiles.rs:81` | `if !std::env::var_os("VICTORY_LEVELS_ON_DEMAND").is_some_and(\|v\| v == "1") {` |
| `VICTORY_LIBRARY_HANDLE` | `crates/victory-gpu/src/pipeline/library.rs:95` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIBRARY_HANDLE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LIBRARY_LOCK` | `crates/victory-gpu/src/pipeline/library.rs:432` | `ON.get_or_init(\|\| std::env::var_os("VICTORY_LIBRARY_LOCK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_LIBRARY_MAP` | `crates/victory-gpu/src/pipeline/library.rs:86` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIBRARY_MAP").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LIBRARY_TRIM` | `crates/victory-gpu/src/pipeline/library.rs:375` | `\|\| !*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIBRARY_TRIM").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LIGHT_PROBE` | `crates/victory-gpu/src/lightprobe.rs:74` | `let path = std::env::var_os("VICTORY_LIGHT_PROBE").filter(\|v\| !v.is_empty() && v != "0")?;` |
| `VICTORY_LIGHT_PROBE_LUX` | `crates/victory-gpu/src/lightprobe.rs:49` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIGHT_PROBE_LUX").is_some_and(\|v\| v == "1"))` |
| `VICTORY_LIGHT_REFRESH` | `crates/victory-gpu/src/watch.rs:1813` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIGHT_REFRESH").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LIST_POOL` | `crates/victory-gpu/src/list.rs:249` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_LIST_POOL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_LIST_SLOTS` | `crates/victory-gpu/src/draw.rs:4555` | `std::env::var("VICTORY_LIST_SLOTS")` |
| `VICTORY_LOG` | `crates/victory-core/src/logging.rs:40` | `let filter = std::env::var("VICTORY_LOG")` |
| `VICTORY_LOG_FILE` | `crates/victory-core/src/logging.rs:45` | `let file = std::env::var_os("VICTORY_LOG_FILE").and_then(\|path\| {` |
| `VICTORY_MAPPED_BY_PAGE` | `crates/victory-gpu/src/texture.rs:1823` | `if *BY_PAGE.get_or_init(\|\| std::env::var_os("VICTORY_MAPPED_BY_PAGE").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_MAPPED_BY_VIEWS` | `crates/victory-gpu/src/texture.rs:1800` | `if !*BY_VIEWS.get_or_init(\|\| std::env::var_os("VICTORY_MAPPED_BY_VIEWS").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_MAP_LEAN` | `crates/victory-hle/src/modules/xmem.rs:1064` | `static ON: LazyLock<bool> = LazyLock::new(\|\| std::env::var_os("VICTORY_MAP_LEAN").is_none_or(\|v\| v != "0"));` |
| `VICTORY_MAP_THREADS` | `crates/victory-hle/src/modules/xmem.rs:1548` | `match std::env::var("VICTORY_MAP_THREADS") {` |
| `VICTORY_MEMORY_CARD_MB` | `crates/victory-gpu/src/shadow.rs:5681` | `let mb = std::env::var("VICTORY_MEMORY_CARD_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok());` |
| `VICTORY_MEMORY_CATEGORIES` | `crates/victory-gpu/src/copystat.rs:618` | `*ON.get_or_init(\|\| crate::switch::on("VICTORY_MEMORY_CATEGORIES"))` |
| `VICTORY_MEMORY_DUMP` | `crates/victory-gpu/src/memory.rs:1197` | `FOLDER.get_or_init(\|\| std::env::var_os("VICTORY_MEMORY_DUMP").map(Into::into)).as_ref()` |
| `VICTORY_MEMORY_MAP` | `crates/victory-gpu/src/copystat.rs:609` | `*EVERY.get_or_init(\|\| match std::env::var("VICTORY_MEMORY_MAP") {` |
| `VICTORY_MESH_OUTPUT_STRICT` | `crates/victory-shader/src/emit/lower.rs:5210` | shortcut: outputs past the cap even at the lane count are still emitted with the lower maxima (drivers take them); refuse them here if one hangs. Experiment (`VICTORY_MESH_OUTPUT_STRICT=1`): they are refused. |
| `VICTORY_MESH_TEST` | `crates/victory-gpu/src/draw.rs:500` | `*ON.get_or_init(\|\| match std::env::var("VICTORY_MESH_TEST").as_deref() {` |
| `VICTORY_METER_THREAD` | `crates/victory-gpu/src/host.rs:9240` | `let on = *ON.get_or_init(\|\| std::env::var("VICTORY_METER_THREAD").as_deref() != Ok("0"));` |
| `VICTORY_MOUSE_INVERT_Y` | `crates/victory-hle/src/modules/gameinput.rs:165` | `LazyLock::new(\|\| std::env::var("VICTORY_MOUSE_INVERT_Y").is_ok_and(\|v\| parse_env_flag(&v)));` |
| `VICTORY_MOUSE_SENS` | `crates/victory-hle/src/modules/gameinput.rs:152` | `std::env::var("VICTORY_MOUSE_SENS")` |
| `VICTORY_ONE_PAD` | `crates/victory-hle/src/modules/gameinput.rs:379` | `std::env::var_os("VICTORY_ONE_PAD").is_none_or(\|v\| v != "0")` |
| `VICTORY_OUTPUT` | `crates/victory-loader/src/resolution.rs:49` | `let spec = std::env::var("VICTORY_OUTPUT").ok()?;` |
| `VICTORY_PAGE_PARTS` | `crates/victory-gpu/src/watch.rs:54` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PAGE_PARTS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_PAGE_WRITES` | `crates/victory-gpu/src/watch.rs:3905` | `*MODE.get_or_init(\|\| match std::env::var("VICTORY_PAGE_WRITES").as_deref().map(str::trim) {` |
| `VICTORY_PAIRS` | `apps/victory/src/translate.rs:288` | `let pairs: Vec<(String, String)> = std::env::var("VICTORY_PAIRS")` |
| `VICTORY_PANEL` | `crates/victory-gpu/src/host/panel.rs:58` | `*ON.get_or_init(\|\| crate::switch::on("VICTORY_PANEL"))` |
| `VICTORY_PATCH_CLZERO` | `crates/victory-loader/src/console_insn.rs:76` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PATCH_CLZERO").is_none_or(\|v\| v != "0"))` |
| `VICTORY_PATCH_WAITS` | `crates/victory-loader/src/console_insn.rs:57` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PATCH_WAITS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_PC_DXC` | `crates/victory-gpu/src/pipeline/host.rs:1128` | `let dxc = match std::env::var_os("VICTORY_PC_DXC") {` |
| `VICTORY_PICKED_MB` | `crates/victory-gpu/src/picked.rs:76` | `let mb = std::env::var("VICTORY_PICKED_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok());` |
| `VICTORY_PICKED_WRITES` | `crates/victory-gpu/src/picked.rs:60` | `*STAGE.get_or_init(\|\| match std::env::var("VICTORY_PICKED_WRITES").as_deref() {` |
| `VICTORY_PIPELINE_BOOK` | `crates/victory-gpu/src/pipeline/known.rs:47` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PIPELINE_BOOK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_PIPELINE_LOWEST` | `crates/victory-gpu/src/pipeline/make.rs:734` | Below the title's own threads (loading, recording), and the streaming one, which is below normal itself (`VICTORY_PIPELINE_LOWEST=0`: level with it, as before). |
| `VICTORY_PIPELINE_SLOW` | `crates/victory-gpu/src/pipeline/make.rs:558` | `if std::env::var_os("VICTORY_PIPELINE_SLOW").is_some_and(\|v\| v == "0") {` |
| `VICTORY_PIPELINE_WAIT_MS` | `crates/victory-gpu/src/pipeline/make.rs:392` | `let millis = std::env::var("VICTORY_PIPELINE_WAIT_MS")` |
| `VICTORY_PIPELINE_WAIT_SHARED` | `crates/victory-gpu/src/pipeline/make.rs:473` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PIPELINE_WAIT_SHARED").is_none_or(\|v\| v != "0"))` |
| `VICTORY_PIPELINE_WORKERS` | `crates/victory-gpu/src/pipeline/make.rs:705` | `std::env::var("VICTORY_PIPELINE_WORKERS")` |
| `VICTORY_PLACED_FILLER` | `crates/victory-gpu/src/resource.rs:3155` | `if !*KEPT.get_or_init(\|\| std::env::var_os("VICTORY_PLACED_FILLER").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_PLACED_ORDER` | `crates/victory-gpu/src/host/card_steps.rs:99` | `if let Some(on) = crate::ab::pick("VICTORY_PLACED_ORDER") {` |
| `VICTORY_PLACED_READERS` | `crates/victory-gpu/src/host/place.rs:119` | `let all = *ALL.get_or_init(\|\| std::env::var_os("VICTORY_PLACED_READERS").is_some_and(\|v\| v == "0"));` |
| `VICTORY_PLANES` | `crates/victory-gpu/src/compose.rs:43` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_PLANES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_POKE` | `apps/victory/src/run.rs:372` | `let Ok(list) = std::env::var("VICTORY_POKE") else {` |
| `VICTORY_POOL_SMALL` | `crates/victory-gpu/src/pool.rs:485` | `if let Some(on) = crate::ab::pick("VICTORY_POOL_SMALL") {` |
| `VICTORY_POP_ALL` | `crates/victory-gpu/src/popwatch.rs:314` | `let all = std::env::var_os("VICTORY_POP_ALL").is_some_and(\|v\| v == "1");` |
| `VICTORY_POP_FOLDER` | `crates/victory-gpu/src/popwatch.rs:295` | `let folder = PathBuf::from(std::env::var_os("VICTORY_POP_FOLDER")?);` |
| `VICTORY_POP_WATCH` | `crates/victory-gpu/src/popwatch.rs:46` | `ASKED.get_or_init(\|\| std::env::var("VICTORY_POP_WATCH").map(\|v\| parse(&v)).unwrap_or_default())` |
| `VICTORY_PORT_CBV` | `crates/victory-shader/src/emit/shader.rs:214` | `*ON.get_or_init(\|\| std::env::var("VICTORY_PORT_CBV").is_ok_and(\|v\| v.trim() == "1"))` |
| `VICTORY_PORT_CONSTANTS` | `crates/victory-gpu/src/port.rs:79` | Read once, here: the switch of renderer port #1. |
| `VICTORY_PORT_DESCRIPTORS` | `crates/victory-gpu/src/port_descriptors.rs:44` | Read once, here: the switch of renderer port #2. |
| `VICTORY_PORT_DESCRIPTORS_CHECK` | `crates/victory-gpu/src/port_descriptors.rs:238` | `*N.get_or_init(\|\| std::env::var("VICTORY_PORT_DESCRIPTORS_CHECK").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(16usize))` |
| `VICTORY_PORT_DESCRIPTORS_EVERY` | `crates/victory-gpu/src/port_descriptors.rs:231` | `*N.get_or_init(\|\| std::env::var("VICTORY_PORT_DESCRIPTORS_EVERY").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(8u64).max(1))` |
| `VICTORY_PORT_GUARD` | `crates/victory-gpu/src/watch.rs:1854` | `if let Some(on) = crate::ab::pick("VICTORY_PORT_GUARD") {` |
| `VICTORY_PORT_GUARD_PLAN` | `crates/victory-gpu/src/watch.rs:1880` | `if let Some(on) = crate::ab::pick("VICTORY_PORT_GUARD_PLAN") {` |
| `VICTORY_PORT_JOURNAL` | `crates/victory-gpu/src/port_journal.rs:131` | `if crate::ab::bit("VICTORY_PORT_JOURNAL").is_some() {` |
| `VICTORY_PORT_PRIVATE` | `crates/victory-hle/src/modules/xmem.rs:1272` | `port_on() && on_wine() && std::env::var_os("VICTORY_PORT_PRIVATE").is_none_or(\|v\| v != "0")` |
| `VICTORY_PROBE` | `crates/victory-shader/src/emit/probe_tests.rs:15` | `let Some(folder) = std::env::var_os("VICTORY_PROBE") else { return };` |
| `VICTORY_PROCESS_PRIORITY` | `crates/victory-hle/src/runtime.rs:284` | `if std::env::var_os("VICTORY_PROCESS_PRIORITY").is_some_and(\|v\| v == "normal" \|\| v == "0") {` |
| `VICTORY_PROFILE` | `crates/victory-loader/src/profile.rs:107` | `let Ok(list) = std::env::var("VICTORY_PROFILE") else {` |
| `VICTORY_QUEUE_WAIT` | `crates/victory-gpu/src/queue.rs:75` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_QUEUE_WAIT").is_none_or(\|v\| v != "0"))` |
| `VICTORY_QUICK_MIRROR` | `crates/victory-gpu/src/descriptor/host.rs:4929` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_QUICK_MIRROR").is_none_or(\|v\| v != "0"))` |
| `VICTORY_RAW_VIEWS` | `crates/victory-gpu/src/descriptor/host.rs:1618` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_RAW_VIEWS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_RDNA_FLOAT` | `crates/victory-shader/src/emit/mod.rs:243` | `let value = std::env::var("VICTORY_RDNA_FLOAT").ok();` |
| `VICTORY_READ_BACK` | `crates/victory-gpu/src/list.rs:1211` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_READ_BACK").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_RECHECK_SOON` | `crates/victory-gpu/src/draw.rs:206` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_RECHECK_SOON").is_none_or(\|v\| v != "0"))` |
| `VICTORY_RECORD` | `crates/victory-gpu/src/replay/record.rs:61` | `let folder = PathBuf::from(std::env::var_os("VICTORY_RECORD").filter(\|v\| !v.is_empty())?);` |
| `VICTORY_RECORD_ALWAYS` | `crates/victory-gpu/src/replay/record.rs:67` | `let always = std::env::var_os("VICTORY_RECORD_ALWAYS").is_some_and(\|v\| v == "1");` |
| `VICTORY_RECORD_AT` | `crates/victory-gpu/src/replay/record.rs:62` | `let at = parse_at(&std::env::var("VICTORY_RECORD_AT").unwrap_or_default());` |
| `VICTORY_RECORD_FRAMES` | `crates/victory-gpu/src/replay/record.rs:63` | `let frames = std::env::var("VICTORY_RECORD_FRAMES")` |
| `VICTORY_REFRESH_AHEAD` | `crates/victory-gpu/src/host.rs:8022` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_REFRESH_AHEAD").is_none_or(\|v\| v != "0") && wide_refresh() && crate::watch::light())` |
| `VICTORY_REFRESH_CHECK` | `crates/victory-gpu/src/shadow.rs:4221` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_REFRESH_CHECK").is_some_and(\|v\| v == "1")) {` |
| `VICTORY_REFRESH_FRONT` | `crates/victory-gpu/src/host.rs:8041` | `ahead_of_writes() && (joins_asked().0 > 1 \|\| *ON.get_or_init(\|\| crate::switch::on("VICTORY_REFRESH_FRONT")))` |
| `VICTORY_RELAY` | `crates/victory-gpu/src/host.rs:2655` | Stage 2 unless `VICTORY_RELAY=1` asks for the first one (the default since the walls of the first room were found drawn in every run with this set and in fewer than half without it). |
| `VICTORY_RELAY_COPY` | `crates/victory-gpu/src/host.rs:2676` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_RELAY_COPY").is_some_and(\|v\| v == "1"))` |
| `VICTORY_RELOOK_MS` | `crates/victory-gpu/src/draw.rs:2378` | `std::env::var("VICTORY_RELOOK_MS")` |
| `VICTORY_RENDER_SCALE` | `crates/victory-loader/src/resolution.rs:69` | `let spec = std::env::var("VICTORY_RENDER_SCALE").ok()?;` |
| `VICTORY_REPLAY_GBV` | `crates/victory-gpu/src/replay/play.rs:3461` | `if std::env::var_os("VICTORY_REPLAY_GBV").is_some()` |
| `VICTORY_REPLAY_PEEK` | `crates/victory-gpu/src/replay/play/diverge.rs:975` | `if kinds.len() > 1 \|\| std::env::var_os("VICTORY_REPLAY_PEEK").is_some() {` |
| `VICTORY_RESIDENCY` | `crates/victory-gpu/src/residency.rs:22` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_RESIDENCY").is_some_and(\|v\| v == "1"))` |
| `VICTORY_RESIDENCY_LIMITED` | `crates/victory-gpu/src/residency.rs:119` | `on() && (std::env::var_os("VICTORY_RESIDENCY_LIMITED").is_some_and(\|v\| v == "1")` |
| `VICTORY_REUPLOAD_WHEN_FULL` | `crates/victory-gpu/src/draw.rs:771` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_REUPLOAD_WHEN_FULL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_RIPE_BLOCKS` | `crates/victory-gpu/src/pool.rs:106` | `*AHEAD.get_or_init(\|\| std::env::var("VICTORY_RIPE_BLOCKS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(12))` |
| `VICTORY_ROOT_SRV_DIRECT` | `crates/victory-gpu/src/pipeline/host.rs:355` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_ROOT_SRV_DIRECT").is_none())` |
| `VICTORY_ROOT_UAV_MB` | `crates/victory-gpu/src/draw.rs:1849` | `std::env::var("VICTORY_ROOT_UAV_MB")` |
| `VICTORY_ROOT_VIEW_MB` | `crates/victory-gpu/src/draw.rs:830` | `std::env::var("VICTORY_ROOT_VIEW_MB")` |
| `VICTORY_SAFE_COPY` | `crates/victory-gpu/src/safecopy.rs:383` | `let on = std::env::var_os("VICTORY_SAFE_COPY").is_none_or(\|v\| v != "0");` |
| `VICTORY_SAVE_CHILD` | `crates/victory-hle/src/modules/xgamesave.rs:1050` | `let (Ok(root), Ok(op)) = (std::env::var("VICTORY_SAVE_CHILD"), std::env::var("VICTORY_SAVE_OP")) else {` |
| `VICTORY_SAVE_OP` | `crates/victory-hle/src/modules/xgamesave.rs:1050` | `let (Ok(root), Ok(op)) = (std::env::var("VICTORY_SAVE_CHILD"), std::env::var("VICTORY_SAVE_OP")) else {` |
| `VICTORY_SAVE_STOP` | `crates/victory-hle/src/modules/xgamesave.rs:998` | `let Ok(stop) = std::env::var("VICTORY_SAVE_STOP") else {` |
| `VICTORY_SCISSOR_TEST` | `crates/victory-gpu/src/draw.rs:491` | `*ON.get_or_init(\|\| std::env::var("VICTORY_SCISSOR_TEST").as_deref() == Ok("full"))` |
| `VICTORY_SCRATCH_POOL` | `crates/victory-gpu/src/host.rs:2042` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SCRATCH_POOL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_SCREEN_WAIT_MS` | `crates/victory-gpu/src/pipeline/make.rs:406` | `let millis = std::env::var("VICTORY_SCREEN_WAIT_MS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(10_000);` |
| `VICTORY_SECTION_WINDOW` | `crates/victory-hle/src/modules/xmem.rs:424` | `LazyLock::new(\|\| std::env::var_os("VICTORY_SECTION_WINDOW").is_none_or(\|v\| v != "0"));` |
| `VICTORY_SEND_BAR` | `crates/victory-gpu/src/host/send.rs:135` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SEND_BAR").is_some_and(\|v\| v == "1"))` |
| `VICTORY_SEND_CHANGED` | `crates/victory-gpu/src/host.rs:10897` | `let exact = std::env::var_os("VICTORY_SEND_CHANGED").is_some_and(\|v\| v != "0");` |
| `VICTORY_SEND_OWN` | `crates/victory-gpu/src/host/send.rs:27` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SEND_OWN").is_none_or(\|v\| v != "0"))` |
| `VICTORY_SHADER_CENSUS` | `crates/victory-shader/src/emit/bitcode/census.rs:63` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SHADER_CENSUS").is_some())` |
| `VICTORY_SHADER_FRESH` | `crates/victory-gpu/src/shader_cache.rs:57` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SHADER_FRESH").is_some_and(\|v\| v == "1"))` |
| `VICTORY_SHADER_KEY` | `crates/victory-gpu/src/shader_cache.rs:50` | `*ON.get_or_init(\|\| std::env::var("VICTORY_SHADER_KEY").is_ok_and(\|v\| v == "source"))` |
| `VICTORY_SHADER_LOOP_LIMIT` | `crates/victory-shader/src/emit/mod.rs:145` | `parse_loop_limit(std::env::var("VICTORY_SHADER_LOOP_LIMIT").ok().as_deref())` |
| `VICTORY_SHADER_OPT` | `crates/victory-shader/src/emit/mod.rs:223` | `*PASSES.get_or_init(\|\| parse_shader_opt(std::env::var("VICTORY_SHADER_OPT").ok().as_deref()))` |
| `VICTORY_SHADER_SAVE` | `crates/victory-gpu/src/pipeline.rs:162` | `VICTORY_SHADER_SAVE=<dir>`: each shader as the title gave it (`.cdxil`) and as translated (`.dxil`), by the hash crash reports name it with |
| `VICTORY_SHOW_AFTER` | `crates/victory-gpu/src/descriptor/host.rs:341` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SHOW_AFTER").is_some_and(\|v\| v != "0"))` |
| `VICTORY_SHOW_NEW_LATER` | `crates/victory-gpu/src/descriptor/host.rs:357` | `if let Some(on) = crate::ab::pick("VICTORY_SHOW_NEW_LATER") {` |
| `VICTORY_SKIP_PIPELINES` | `crates/victory-gpu/src/pipeline.rs:506` | `let value = std::env::var("VICTORY_SKIP_PIPELINES").unwrap_or_default();` |
| `VICTORY_SLOT_CHECK` | `crates/victory-gpu/src/book.rs:86` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SLOT_CHECK").is_some_and(\|v\| v != "0"))` |
| `VICTORY_SLOT_HOLDS` | `crates/victory-gpu/src/descriptor/host.rs:3212` | `let holds = *HOLDS.get_or_init(\|\| std::env::var_os("VICTORY_SLOT_HOLDS").is_none_or(\|v\| v != "0"));` |
| `VICTORY_SNAPSHOT_POOL` | `crates/victory-gpu/src/shadow.rs:1408` | `*MOST.get_or_init(\|\| std::env::var("VICTORY_SNAPSHOT_POOL").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(1024))` |
| `VICTORY_SPANS_QUICK` | `crates/victory-gpu/src/descriptor/host.rs:257` | `if let Some(on) = crate::ab::pick("VICTORY_SPANS_QUICK") {` |
| `VICTORY_SPLIT_WAITS` | `crates/victory-gpu/src/queue.rs:94` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SPLIT_WAITS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_STACKS` | `crates/victory-loader/src/stacks.rs:27` | `let Ok(list) = std::env::var("VICTORY_STACKS") else {` |
| `VICTORY_STALE_TEXTURES` | `crates/victory-gpu/src/descriptor/host.rs:936` | `*RULE.get_or_init(\|\| match std::env::var("VICTORY_STALE_TEXTURES").as_deref() {` |
| `VICTORY_STORE_BESIDE` | `crates/victory-gpu/src/titlewrite.rs:78` | `asked_for!("VICTORY_STORE_BESIDE")` |
| `VICTORY_STREAM_NOTICE` | `crates/victory-hle/src/modules/xmem.rs:613` | `LazyLock::new(\|\| std::env::var_os("VICTORY_STREAM_NOTICE").is_none_or(\|v\| v != "0"));` |
| `VICTORY_STREAM_PRIORITY` | `crates/victory-hle/src/modules/xmem.rs:1078` | `LazyLock::new(\|\| std::env::var_os("VICTORY_STREAM_PRIORITY").is_none_or(\|v\| v != "0"));` |
| `VICTORY_STRICT_JOINS` | `crates/victory-shader/src/emit/lower.rs:13294` | `let strict = *STRICT.get_or_init(\|\| std::env::var_os("VICTORY_STRICT_JOINS").is_some());` |
| `VICTORY_SWEEP` | `crates/victory-gpu/src/host.rs:543` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_SWEEP").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_SWEEP_PER_HEAP` | `crates/victory-gpu/src/draw.rs:609` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_SWEEP_PER_HEAP").is_some_and(\|v\| v == "1"))` |
| `VICTORY_SYNC_FINE` | `crates/victory-gpu/src/descriptor.rs:685` | `let default_fine = \|\| *ON.get_or_init(\|\| std::env::var_os("VICTORY_SYNC_FINE").is_some_and(\|v\| v != "0"));` |
| `VICTORY_SYNC_IN_PLACE` | `crates/victory-gpu/src/descriptor.rs:662` | `if let Some(on) = crate::ab::pick("VICTORY_SYNC_IN_PLACE") {` |
| `VICTORY_TABLED_TEXTURES` | `crates/victory-gpu/src/descriptor/host.rs:1022` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TABLED_TEXTURES").is_none_or(\|v\| v != "1"))` |
| `VICTORY_TEST_D3D_DEBUG` | `crates/victory-gpu/tests/replay.rs:1609` | `let debug = std::env::var_os("VICTORY_TEST_D3D_DEBUG").is_some();` |
| `VICTORY_TEST_ROUNDS` | `crates/victory-gpu/src/host.rs:10886` | `let rounds: usize = std::env::var("VICTORY_TEST_ROUNDS").ok().and_then(\|v\| v.parse().ok()).unwrap_or(120);` |
| `VICTORY_TEXTURE_AWAY_MS` | `crates/victory-gpu/src/descriptor/host.rs:2440` | `std::env::var("VICTORY_TEXTURE_AWAY_MS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(AWAY_MS)` |
| `VICTORY_TEXTURE_BACK` | `crates/victory-gpu/src/texback.rs:34` | `let list = match std::env::var("VICTORY_TEXTURE_BACK").as_deref() {` |
| `VICTORY_TEXTURE_BUDGET_MB` | `crates/victory-gpu/src/resource.rs:1781` | `let mb = std::env::var("VICTORY_TEXTURE_BUDGET_MB").ok()?;` |
| `VICTORY_TEXTURE_CATCHUP` | `crates/victory-gpu/src/draw.rs:2409` | `let catchup = *CATCHUP.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_CATCHUP").is_none_or(\|v\| v != "0"));` |
| `VICTORY_TEXTURE_COPY` | `crates/victory-gpu/src/texture.rs:478` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_COPY").is_some_and(\|v\| v == "1"))` |
| `VICTORY_TEXTURE_FILL` | `crates/victory-gpu/src/texture.rs:414` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_FILL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TEXTURE_GUARD` | `crates/victory-gpu/src/texture.rs:1299` | `&& *GUARD.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_GUARD").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TEXTURE_HOT` | `crates/victory-gpu/src/texture.rs:126` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_HOT").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TEXTURE_KEEP` | `crates/victory-gpu/src/host.rs:195` | `let keep = *KEEP.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_KEEP").is_none_or(\|v\| v != "0"));` |
| `VICTORY_TEXTURE_LOOK_MS` | `crates/victory-gpu/src/draw.rs:4748` | `let ms = std::env::var("VICTORY_TEXTURE_LOOK_MS").ok()?.trim().parse::<u64>().ok().filter(\|&ms\| ms > 0)?;` |
| `VICTORY_TEXTURE_MAX` | `crates/victory-gpu/src/resource.rs:1308` | `std::env::var("VICTORY_TEXTURE_MAX")` |
| `VICTORY_TEXTURE_NO_WAIT` | `crates/victory-gpu/src/texture.rs:387` | `*ON.get_or_init(\|\| match std::env::var_os("VICTORY_TEXTURE_NO_WAIT") {` |
| `VICTORY_TEXTURE_ONCE` | `crates/victory-gpu/src/texture.rs:697` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_ONCE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TEXTURE_POOL` | `crates/victory-gpu/src/pool.rs:89` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_POOL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TEXTURE_ROOM_PERCENT` | `crates/victory-gpu/src/resource.rs:1868` | `std::env::var("VICTORY_TEXTURE_ROOM_PERCENT")` |
| `VICTORY_TEXTURE_SAME` | `crates/victory-gpu/src/texture.rs:1627` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_SAME").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_TEXTURE_STAGE_MB` | `crates/victory-gpu/src/draw.rs:2282` | `std::env::var("VICTORY_TEXTURE_STAGE_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok())` |
| `VICTORY_TEXTURE_STAGE_MS` | `crates/victory-gpu/src/draw.rs:2403` | `std::env::var("VICTORY_TEXTURE_STAGE_MS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(250)` |
| `VICTORY_TEXTURE_STORE` | `crates/victory-gpu/src/texstore.rs:92` | `let folder = PathBuf::from(std::env::var_os("VICTORY_TEXTURE_STORE").filter(\|v\| !v.is_empty() && v != "0")?);` |
| `VICTORY_TEXTURE_SWEEP` | `crates/victory-gpu/src/resource.rs:2120` | `if !*ON.get_or_init(\|\| std::env::var_os("VICTORY_TEXTURE_SWEEP").is_none_or(\|v\| v != "0")) {` |
| `VICTORY_THIN` | `crates/victory-gpu/src/list/thin.rs:58` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_THIN").is_some_and(\|v\| v == "1"))` |
| `VICTORY_THIN_THREADS` | `crates/victory-gpu/src/list/thin.rs:308` | `let threads = std::env::var("VICTORY_THIN_THREADS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(8usize).clamp(1, 32);` |
| `VICTORY_THREAD_DIMENSIONS` | `crates/victory-gpu/src/draw.rs:4274` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_THREAD_DIMENSIONS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TILES_TEST_CARD` | `crates/victory-gpu/src/tiles.rs:800` | `let card = std::env::var_os("VICTORY_TILES_TEST_CARD").is_some_and(\|v\| v == "1");` |
| `VICTORY_TIMELINE` | `crates/victory-gpu/src/timeline/record.rs:467` | `let file = std::env::var_os("VICTORY_TIMELINE").filter(\|v\| !v.is_empty())?;` |
| `VICTORY_TIMER_LOG` | `crates/victory-gpu/src/frame.rs:257` | `*ON.get_or_init(\|\| std::env::var("VICTORY_TIMER_LOG").is_ok_and(\|v\| v.trim() == "1"))` |
| `VICTORY_TITLE_FPS` | `apps/victory/src/run.rs:213` | `let asked = std::env::var("VICTORY_TITLE_FPS").ok();` |
| `VICTORY_TITLE_PRIORITIES` | `crates/victory-hle/src/modules/kernel.rs:431` | `let as_set = *AS_SET.get_or_init(\|\| std::env::var_os("VICTORY_TITLE_PRIORITIES").is_some_and(\|v\| v == "0"));` |
| `VICTORY_TRAIL` | `crates/victory-gpu/src/host.rs:654` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_TRAIL").is_none_or(\|v\| v != "0"))` |
| `VICTORY_TRANSLATE_ONLY` | `apps/victory/src/translate.rs:514` | `std::env::var("VICTORY_TRANSLATE_ONLY")` |
| `VICTORY_TRAP_LOG` | `crates/victory-loader/src/thunks.rs:160` | `let Some(log) = std::env::var_os("VICTORY_TRAP_LOG") else {` |
| `VICTORY_UAV_RECHECK` | `crates/victory-gpu/src/descriptor/host.rs:877` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_UAV_RECHECK").is_none_or(\|v\| v != "0"))` |
| `VICTORY_UNDER_THREADS` | `crates/victory-gpu/src/land.rs:336` | `let threads = std::env::var("VICTORY_UNDER_THREADS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(6usize);` |
| `VICTORY_UNDER_WORDS` | `crates/victory-gpu/src/host/send.rs:60` | `*ON.get_or_init(\|\| own() && std::env::var_os("VICTORY_UNDER_WORDS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_UNWATCHED_FRAMES` | `crates/victory-gpu/src/draw.rs:982` | `std::env::var("VICTORY_UNWATCHED_FRAMES").ok().and_then(\|v\| v.parse().ok()).unwrap_or(1)` |
| `VICTORY_UNWIND_CHECKS` | `crates/victory-loader/src/crash.rs:673` | VICTORY_UNWIND_CHECKS=0 selects the original stack walk for A/B runs. |
| `VICTORY_UPCOPY_CHECK` | `crates/victory-gpu/src/host/upcheck.rs:33` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_UPCOPY_CHECK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_UPLOAD_AHEAD` | `crates/victory-gpu/src/popwatch.rs:203` | `+ 2 * usize::from(crate::ab::pick("VICTORY_UPLOAD_AHEAD").unwrap_or(false)),` |
| `VICTORY_UPLOAD_LOW` | `crates/victory-gpu/src/upload.rs:42` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_UPLOAD_LOW").is_none_or(\|v\| v != "0"))` |
| `VICTORY_UPSCALER` | `crates/victory-loader/src/resolution.rs:94` | `let spec = std::env::var("VICTORY_UPSCALER").ok()?;` |
| `VICTORY_UP_QUEUE` | `crates/victory-gpu/src/host/upq.rs:37` | `if let Some(on) = crate::ab::pick("VICTORY_UP_QUEUE") {` |
| `VICTORY_VIEW_ASK` | `crates/victory-gpu/src/watch.rs:871` | Off by default: skipping the kernel's answer crashed the title in two Proton runs (Breakpad, exit 99) where the same binary with the skip off was PASS; `VICTORY_VIEW_ASK=1` turns it on for A/B. |
| `VICTORY_VIEW_BYTES` | `crates/victory-gpu/src/descriptor/host.rs:1448` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_VIEW_BYTES").is_none_or(\|v\| v != "0"))` |
| `VICTORY_VIEW_COPY` | `crates/victory-gpu/src/descriptor/host.rs:3689` | `if std::env::var_os("VICTORY_VIEW_COPY").is_some_and(\|v\| v == "0") {` |
| `VICTORY_VIEW_EXTENT` | `crates/victory-gpu/src/descriptor/host.rs:3860` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_VIEW_EXTENT").is_none_or(\|v\| v != "0"))` |
| `VICTORY_VIEW_GUARD` | `crates/victory-gpu/src/watch.rs:3496` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_VIEW_GUARD").is_none_or(\|v\| v != "0"))` |
| `VICTORY_VIEW_INLINE` | `crates/victory-gpu/src/descriptor.rs:1140` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_VIEW_INLINE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_VIEW_KNOWN` | `crates/victory-gpu/src/watch.rs:925` | `let on = std::env::var_os("VICTORY_VIEW_KNOWN").is_some_and(\|v\| v == "1");` |
| `VICTORY_VIEW_LIMIT` | `apps/victory/src/main.rs:229` | `VICTORY_VIEW_LIMIT=<null slot>`: translate as on a host whose view heap is capped |
| `VICTORY_VIEW_THREADS` | `crates/victory-gpu/src/land.rs:351` | `let threads = std::env::var("VICTORY_VIEW_THREADS").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(if records { 6usize } else { 4 });` |
| `VICTORY_WAIT_ASK` | `crates/victory-gpu/src/list.rs:2009` | `if *ASK.get_or_init(\|\| std::env::var_os("VICTORY_WAIT_ASK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_WAIT_FORCE` | `crates/victory-gpu/src/queue.rs:123` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WAIT_FORCE").is_none_or(\|v\| v != "0"))` |
| `VICTORY_WAIT_RESIDENT` | `crates/victory-gpu/src/host.rs:236` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WAIT_RESIDENT").is_none_or(\|v\| v != "0"))` |
| `VICTORY_WALLS_TRACE` | `crates/victory-gpu/src/host.rs:4051` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WALLS_TRACE").is_some_and(\|v\| v == "1" \|\| v == "2"))` |
| `VICTORY_WARM_BAD` | `crates/victory-gpu/src/pipeline/known.rs:264` | `std::env::var_os("VICTORY_WARM_BAD").is_some_and(\|v\| v == "0")` |
| `VICTORY_WARM_SECONDS` | `apps/victory/src/translate.rs:185` | `VICTORY_WARM_SECONDS=<n>`: stop taking new shaders after n seconds (what is done stays in the cache; the next warm-up goes on from there). |
| `VICTORY_WARP` | `crates/victory-shader/src/emit/diff_tests.rs:1189` | `let warp = std::env::var("VICTORY_WARP").is_ok_and(\|v\| v == "1");` |
| `VICTORY_WATCH` | `apps/victory/src/run.rs:301` | `let Ok(list) = std::env::var("VICTORY_WATCH") else {` |
| `VICTORY_WAVE_DEEP_SKIPS` | `crates/victory-shader/src/emit/mod.rs:555` | Before anything approximate, the exact forms that cost group barriers. Every skip left out that the code after it cannot see ([`ir::without_skips`], `deep`): most of the body is then code every lane runs, where the two h |
| `VICTORY_WAVE_DUMP` | `crates/victory-shader/src/emit/lower.rs:1390` | `if std::env::var_os("VICTORY_WAVE_DUMP").is_some() {` |
| `VICTORY_WAVE_LOCAL` | `crates/victory-shader/src/emit/mod.rs:501` | `let local_on = std::env::var_os("VICTORY_WAVE_LOCAL").is_none_or(\|v\| v != "0");` |
| `VICTORY_WAVE_OWN_BITS` | `crates/victory-shader/src/emit/lower.rs:1511` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WAVE_OWN_BITS").is_none_or(\|v\| v != "0"))` |
| `VICTORY_WAVE_WHY` | `crates/victory-shader/src/emit/lower.rs:1908` | `VICTORY_WAVE_WHY=1`: why a program keeps 64-lane waves (one line per reason) |
| `VICTORY_WAVE_WIDE` | `crates/victory-shader/src/emit/mod.rs:545` | Off unless asked for (`VICTORY_WAVE_WIDE=1`), for a console wave run as two host waves: this form puts group barriers inside branches and loops, and runs 121-124 lost the card in a submission of two programs that had jus |
| `VICTORY_WC_NO_BACK` | `crates/victory-gpu/src/shadow.rs:236` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WC_NO_BACK").is_some_and(\|v\| v == "1"))` |
| `VICTORY_WC_NO_BACK_MIN_KB` | `crates/victory-gpu/src/shadow.rs:247` | `std::env::var("VICTORY_WC_NO_BACK_MIN_KB")` |
| `VICTORY_WIDE_BACK` | `crates/victory-gpu/src/shadow.rs:1574` | On by default; `VICTORY_WIDE_BACK=0` turns it off. |
| `VICTORY_WIDE_FILLS` | `crates/victory-gpu/src/host.rs:8381` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WIDE_FILLS").is_none_or(\|v\| v != "0") && wide_refresh())` |
| `VICTORY_WIDE_MERGE` | `crates/victory-gpu/src/host.rs:2339` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WIDE_MERGE").is_some_and(\|v\| v == "1"))` |
| `VICTORY_WIDE_REFRESH` | `crates/victory-gpu/src/host.rs:7950` | `std::env::var("VICTORY_WIDE_REFRESH").ok().as_deref(),` |
| `VICTORY_WIDE_SPIN` | `crates/victory-gpu/src/shadow.rs:1593` | `let most = *MOST.get_or_init(\|\| std::env::var("VICTORY_WIDE_SPIN").ok().and_then(\|v\| v.trim().parse().ok()).unwrap_or(0));` |
| `VICTORY_WIDE_TEXTURES` | `crates/victory-gpu/src/host.rs:8399` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WIDE_TEXTURES").is_none_or(\|v\| v != "0") && wide_refresh())` |
| `VICTORY_WIDE_THREADS` | `crates/victory-gpu/src/shadow.rs:1614` | `std::env::var("VICTORY_WIDE_THREADS")` |
| `VICTORY_WINDOWS_BAR_MB` | `crates/victory-gpu/src/shadow.rs:609` | `std::env::var("VICTORY_WINDOWS_BAR_MB").ok().and_then(\|v\| v.trim().parse::<u64>().ok()).unwrap_or(0) << 20` |
| `VICTORY_WINDOWS_OWN` | `crates/victory-gpu/src/shadow.rs:647` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WINDOWS_OWN").is_some_and(\|v\| v == "1"))` |
| `VICTORY_WINDOW_BUDGET_MB` | `crates/victory-gpu/src/shadow.rs:3076` | `std::env::var("VICTORY_WINDOW_BUDGET_MB")` |
| `VICTORY_WINDOW_KB` | `crates/victory-gpu/src/shadow.rs:5537` | `let kb = std::env::var("VICTORY_WINDOW_KB").ok().and_then(\|v\| v.trim().parse::<u64>().ok());` |
| `VICTORY_WINDOW_MAX` | `crates/victory-hle/src/modules/lifecycle.rs:182` | `let value = std::env::var_os("VICTORY_WINDOW_MAX")?;` |
| `VICTORY_WINDOW_TAILS` | `crates/victory-gpu/src/shadow.rs:5576` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WINDOW_TAILS").is_some_and(\|v\| v == "1"))` |
| `VICTORY_WRITE_SITES` | `crates/victory-gpu/src/titlewrite.rs:274` | `if std::env::var_os("VICTORY_WRITE_SITES").is_none()` |
| `VICTORY_WRITE_SKIP` | `crates/victory-gpu/src/draw.rs:241` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_WRITE_SKIP").is_none_or(\|v\| v != "0"))` |
| `VICTORY_XMA_DUMP` | `crates/victory-hle/src/modules/audio.rs:730` | `let Some(dir) = std::env::var_os("VICTORY_XMA_DUMP") else {` |
| `VICTORY_XMA_REFERENCE` | `crates/victory-formats/src/xma.rs:1788` | `let dir = std::path::PathBuf::from(std::env::var("VICTORY_XMA_REFERENCE").unwrap());` |
| `VICTORY_XMA_REFILL` | `crates/victory-hle/src/modules/audio.rs:620` | `*ON.get_or_init(\|\| std::env::var_os("VICTORY_XMA_REFILL").is_some_and(\|v\| v == "1"))` |
| `VICTORY_XMA_STREAMS` | `crates/victory-formats/src/xma.rs:1743` | `let dir = std::env::var("VICTORY_XMA_STREAMS").unwrap();` |

382 switches.
