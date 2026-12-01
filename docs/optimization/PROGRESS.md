# Progress

## Implemented

- M0 verified the upstream base, current GitHub patch, historical ZIP, workflow and device log. The reference APK was checked against all 87 shipping title IDs, DEX launcher rows and generated runtime profile bytes. The profile equivalence script covers 173 source profiles.
- M1 uses Android's game Surface vote, resets its hold on surface replacement and tracks API success separately from the panel's refresh. The FG chain keeps mipmap and alpha history on frames without output when it can be useful. It skips all per-frame FG GPU work after three consecutive frames without a slot under the fixed-mode refresh ceiling. Brief alternation around the cutoff preserves history. After a gap it requires two submitted alpha predecessors before interpolation.
- M2 separates native and generated acquire durations, successful swapchain acceptance and display confirmations, and logs cold compute-pipeline creation time. ADPF entry point initialization is synchronized. The trace comparator reports on-screen cadence and low FPS from actual display timings.
- Code touched by this cycle is in `dm/gfx/vk_android/{lsfg/lsfg.h,lsfg/lsfg_chain.c,vka.h,vka_framegen.c,vka_fps.c,vka_perf.c,vka_present.c}`, `dm/tools/log_digest.py` and the LSFG Vulkan test. Distribution changes are in `fg.patch` and `.github/workflows/apk.yml`. The workflow uploads the full-profile experimental APK as an Actions artifact.

## Validation

- Forward application of the generated patch on clean upstream reproduced the staged source tree.
- `make -C dm/host/tests android-fgpace android-panel`: both pass with Clang ASan/UBSan.
- `python3 peanuts/tests/test_running_display.py`, `python3 dm/tools/tests/test_android_games.py`, `python3 dm/tools/tests/test_log_digest.py`, `python3 dm/tools/tests/test_docs.py`: 2, 3, 24 and 11 passed.
- `sh peanuts/scripts/check-runtime-profile.sh`: compiler/runtime equivalence passed for 173 source profiles and is checked again in CI.
- `LSFG_REQUIRE_VULKAN=1 python3 peanuts/tests/test_lsfg.py`: validates actual software Vulkan recording and submits with synthetic fixtures. It checks idle dispatch count, recovery, fixed x2/x3/x4 output, flow/size changes, rejection and failed-submission recovery.
- `python3 -m unittest discover -s tools`: four display-trace analysis tests passed.
- [CI run 46702629495](https://github.com/Johnatafgfdgf/Peanutnative-fg/actions/runs/46702629495) passed both jobs on code revision `207d7d1`. It compiled the ARM64 APK, verified all 87 packaged profiles byte for byte and uploaded [peanuts-next-apk](https://github.com/Johnatafgfdgf/Peanutnative-fg/actions/runs/46702629495/artifacts/15515039622).
- The local Peanuts suite completed across 83 test files, including LSFG. Four individual cases were skipped by the existing test fixtures. Three files initially lacked the pinned lz4 dependency and passed after installing it and rerunning.
- Reverting the idle beta check caused the regression to count 34 instead of 29 dispatches. Suspending after the first capped frame instead of the third failed the cadence-boundary regression.

## Next device run

Repeat the baseline and experimental comparison in BENCHMARKS.md. Measure effective refresh, acquire waits by class and cold pipeline creation. If shared GPU scheduling still limits the game, collect per-pass device timestamps and queue pressure before changing admission, threading or resource ownership. The device's effective frequency, sustained FPS and native rendering percentiles remain pending.
