# Milestones

| Milestone | Exit criteria and validation |
| --- | --- |
| M0 Baseline | Reproduce exact upstream and distribution inputs. Record device observations and verify source profile parity with the host profile test. |
| M1 Presentation and FG | Preserve fixed multipliers and history. Test pacing, Android display policy and the actual compute chain with software Vulkan validation. Build full-profile APK. |
| M2 Profiling | Report CPU-side waits, in-queue GPU time when supported, and native frame distribution without per-frame logging. Collect controlled Adreno traces. |
| M3 GPU bottlenecks | Use traces to decide whether to change queue ownership, fences, early admission and warmup. Gate by synchronization validation and device A/B. |
| M4 Shaders and memory | Measure bandwidth, allocations and compiler wall time before changing precision, cache keys or memory layout. |
| M5 Architecture | Compare native and Rust prototypes only at a measured boundary. Require functional parity and a justified safety or performance improvement. |
| M6 Sustained FG | Use measured budget and thermal data to test hysteresis and native-frame protection over 30–60 minutes. |
| M7 Build | Evaluate optimization flags using controlled APK sizes, build times and sustained benchmarks. |
| M8 Delivery | Verify the APK artifact, profiles, external- and internal-display behavior, and regression coverage. |
