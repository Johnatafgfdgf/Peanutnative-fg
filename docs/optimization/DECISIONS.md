# Decisions

- Keep the existing ARM64 guest execution and Vulkan replay for this milestone. The log implicates several intervals in presentation and GPU work. A Rust port of the same submissions, dependencies and shader passes would preserve those costs. Reassess Rust at a measured ownership or concurrency boundary, with a C ABI and comparable tests.
- Preserve mipmap and alpha history for idle frames in fractional generation. Skip beta unless output is recorded. If the fixed refresh ceiling blocks three consecutive frames, skip submission and require two submitted alpha predecessors before resuming interpolation.
- Use the Android game-compatible surface rate vote. Android can override high refresh requests due to device policy, thermal conditions and display mode preferences. See https://developer.android.com/games/optimize/display-refresh-rate-change and https://developer.android.com/media/optimize/performance/frame-rate.
- Keep full-profile packaging and publish experimental builds as Actions artifacts.

- Keep the existing Vulkan scheduling for this phase. First split acquisition and display confirmation by frame class. Compare an earlier admission policy against the timing data before changing queue ownership or adding synchronization primitives.
- Keep DXBC translation and shader precision unchanged. Isolate vkCreateComputePipelines wall time before implementing a persistent LSFG cache or replacing compiler passes. Vulkan pipeline-cache serialization must remain specific to compatible device/driver UUID and cache-format metadata.
- Keep existing release build optimization flags. Controlled PGO or LTO experiments need representative traces and ARM64 measurement, including compile time, output size and instruction-cache effects.
