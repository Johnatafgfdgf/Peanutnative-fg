# Decisions

- Keep the existing ARM64 guest execution and Vulkan replay for this milestone. The log implicates several intervals in presentation and GPU work. A Rust port of the same submissions, dependencies and shader passes would preserve those costs. Reassess Rust at a measured ownership or concurrency boundary, with a C ABI and comparable tests.
- Preserve mipmap and alpha history even during idle generation. The beta chain feeds the current invocation's generated outputs and has no persistent history.
- Use the Android game-compatible surface rate vote. Android can override high refresh requests due to device policy, thermal conditions and display mode preferences. See https://developer.android.com/games/optimize/display-refresh-rate-change and https://developer.android.com/media/optimize/performance/frame-rate.
- Keep full-profile packaging and publish experimental builds as Actions artifacts.
