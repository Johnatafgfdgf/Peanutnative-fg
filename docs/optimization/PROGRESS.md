# Progress

M0 starts from the full-profile distribution baseline recorded in BASELINE.md. M1 targets avoidable LSFG work and Android surface voting. M2 targets native presentation and frame-generation timing. Review synchronization and run the packaged profile verification before handing off an APK. Later milestones depend on controlled device evidence.

## Implemented

- M0: inspected the source, patch, workflow and run log. The baseline APK was independently checked against all 87 shipping title IDs, DEX launcher rows and generated runtime profile bytes. The host equivalence script covered all 173 source profiles.
- M1: switched Surface voting to the Android game compatibility setting, separated failed votes from accepted votes, reset the hold on surface replacement, and removed beta dispatches on frames with no generation. Kept history recording, the existing synchronization, fixed multipliers and the all-profile APK configuration.
- M2: separated native and synthetic acquire durations, swapchain acceptance and display confirmations, and logged cold compute pipeline creation time. Made ADPF symbol initialization atomic across callers and report platform creation failures. Queue-aware per-pass GPU timing, native low-FPS percentiles and a paired physical run remain open.

## Validation

- `make -C dm/host/tests android-fgpace android-panel`: both pass on host with Clang ASan/UBSan.
- `python3 peanuts/tests/test_running_display.py`, `python3 dm/tools/tests/test_android_games.py`, `python3 dm/tools/tests/test_log_digest.py`: 2, 3 and 24 passed.
- `sh peanuts/scripts/check-runtime-profile.sh`: baseline equivalence passed on 173 source profiles. Also runs in experimental CI.
- `LSFG_REQUIRE_VULKAN=1 python3 peanuts/tests/test_lsfg.py`: real chain on software Vulkan with synchronization validation and a synthetic fixture. The regression counts idle dispatches and verifies resumed frame output.
- The branch workflow builds `dev.nxnative.android.nexttest`, verifies packaged assets byte for byte and uploads an Actions artifact.

## Next device run

Repeat the BASELINE/experimental comparison in BENCHMARKS.md. Use the new counters to identify which acquisition class dominates, whether accepted Surface votes alter effective refresh, and whether cold startup belongs to pipeline creation. If GPU submission remains the limit, measure the copy, history and generation sections separately before introducing an adaptive scheduling budget or moving Vulkan work to another queue.
