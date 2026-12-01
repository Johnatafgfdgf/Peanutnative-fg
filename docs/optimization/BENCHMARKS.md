# Benchmarks

Historical device log, with mixed settings and scenes:

- The display timing repeatedly measured about 59.86 Hz. The surface sometimes voted 120 FPS, and once 240 FPS. The compositor's mode decision was not captured.
- Initial LSFG chain creation took 4,046.8 ms. The DLL check with DXBC translation took 89.8 ms. The first three logged rebuilds at the same resolution took 82.3, 32.8 and 25.9 ms.
- One 15-second window recorded 704 motion submissions with zero generated frames. The old chain performed five beta dispatches per motion submission, so this window represents up to 3,520 removable dispatches. This is a code-level count, not a device timing result.
- One backpressure sample reported 44.6 ms summed over the preceding frame's native and synthetic acquire calls. The logged peak example of 60.5 ms measures CPU observation time after submission, including queue and polling latency.
- Android returned error 95 when creating the graphics ADPF session. Plain session creation also failed. Device support needs independent verification.

A/B protocol: compare the baseline and experimental APK at the same resolution, Turnip revision, render options, route and game build. Measure FG off, fixed x2 and target FPS separately. Log effective refresh, swapchain submissions, display timing, native frame intervals, GPU time and temperatures. Run at least three passes from comparable thermal states, then a sustained 30–60 minute pass. Report percentile and low-FPS definitions alongside values. Use Perfetto or GPU profiling for high-risk queue and synchronization changes.
