# Benchmarks

Historical device log, with mixed settings and scenes:

- The display timing repeatedly measured about 59.86 Hz. The surface sometimes voted 120 FPS, and once 240 FPS. The compositor's mode decision was not captured.
- Initial LSFG chain creation took 4,046.8 ms. The DLL check with DXBC translation took 89.8 ms. The first three logged rebuilds at the same resolution took 82.3, 32.8 and 25.9 ms.
- One 15-second window recorded 704 motion submissions with zero generated frames. The old chain performed five beta dispatches per motion submission, so this window represents up to 3,520 removable dispatches. This is a code-level count, not a device timing result.
- One backpressure sample reported 44.6 ms summed over the preceding frame's native and synthetic acquire calls. The logged peak example of 60.5 ms measures CPU observation time after submission, including queue and polling latency.
- Android returned error 95 when creating the graphics ADPF session. Plain session creation also failed. Device support needs independent verification.

A/B protocol: compare the baseline and experimental APK at the same resolution, Turnip revision, render options, route and game build. Measure FG off, fixed x2 and target FPS separately. Log effective refresh, swapchain submissions, display timing, native frame intervals, GPU time and temperatures. Run at least three passes from comparable thermal states, then a sustained 30–60 minute pass. Report percentile and low-FPS definitions alongside values. Use Perfetto or GPU profiling for high-risk queue and synchronization changes.

For a short display-timing diagnostic, set `DM_VK_PRESENT_TRACE=1` in **Advanced → Diagnostics** in both apps and export one session per log. Keep this trace off for the long thermal run because it logs a line per event. Use the same warmup and analysis duration on both traces.

```sh
python3 tools/compare_present_trace.py baseline.zip next.zip --warmup 10 --duration 60
```

The tool uses driver-reported actual presentation timestamps. It reports native on-screen cadence and combined cadence, P50/P95/P99 intervals, and the reciprocal of the mean of the slowest 1% and 0.1% of intervals. It requires at least 100 and 1,000 intervals for the respective lows. This measures display cadence. Native simulation speed, CPU production cadence and GPU execution require separate measurements. The historical log lacks the necessary per-frame trace, so there is no paired percentile result yet.

Software Vulkan regression result: 29 dispatches when updating alpha history without interpolation, compared with 34 when the beta-skip condition is deliberately removed. With fixed x2 and a deterministic 60 FPS source on a 60 Hz panel, the hard ceiling leaves three initial history updates in the 90-frame test and zero steady-state FG dispatches. A cadence alternating around the cutoff retains history and can still generate. Interpolation resumes when the source changes to 30 FPS. These are controlled command-count and correctness observations, not hardware speedups.
