# Known issues

- No physical POCO X6 is available in CI. Effective 120 Hz, native FPS improvements, visual correctness with the user's DLL, thermal behavior, and runtime recognition on-device for all packaged games remain pending.
- The supplied log records both low native FPS and queued generated frames. It does not isolate compute cost from rendering, CPU contention, present queue latency or thermal effects.
- Existing FG and game work share a Vulkan queue. Separate queues, timeline changes and arbitrary synchronization removal require driver-specific measurement and validation.
- Cold LSFG pipeline creation can dominate startup. A cross-run cache and off-thread preparation need evidence for lifetime, collision and driver-version handling.
- Review FG slot and teardown failure paths before relaxing any waits. The existing path can reach command-buffer reset after an error from vkWaitForFences and has incomplete replacement-fence error handling. Add injected failure coverage for these cases.
- The FG-enabled path changes presentation timing even in intervals with zero generated frames. Separating that behavior from the display vote requires validating alternating zero/one output and mode changes.
