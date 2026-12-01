# Architecture

| Subsystem | Source and data flow |
| --- | --- |
| Launch and profiles | Android launcher under android/app selects a game, loads its generated runtime profile and starts the native host through JNI. Gradle uses its full nxGames list to package assets. |
| Guest execution | dm/tools/patch_nso.py rewrites a dumped ARM64 executable for the host. dm/host/loader.c and entry.S load and enter guest ARM64 code directly. dm/host implements Horizon system calls and SDK services. |
| Rendering | dm/gfx/vk_android/vka_worker.c and vka_enc.c replay NVN work. vka_exec.c submits command buffers. vka_mem.c and vka_tex*.c manage memory and image lifetimes. |
| Shaders and pipelines | dm/gfx/tools translates game shader libraries ahead of time. vka_pso.c and the pipeline prewarm code reuse driver pipeline data. LSFG DXBC translation is a distinct runtime path in lsfg_dxbc.cpp. |
| Presentation | vka_present.c drives the Android swapchain on a dedicated thread. Native surface rate votes and WindowManager preferences can influence the panel. Display timing measures refresh and reports presented IDs. |
| Frame generation | vka_framegen.c loads a validated LSFG shader set, updates source history, and submits compute on the rendering queue. lsfg_pacer.c and vka_fg_pace.h select the output count and interval. lsfg_chain.c records the compute passes. |
| Scaling and thermal | The Vulkan replay owns resolution scaling. vka_perf.c observes thermal state and reports frame work to ADPF where the device supports sessions. |
| Build and delivery | The distribution repository applies fg.patch to the upstream tag, builds an ARM64 host with Gradle, CMake and Android NDK, stages the offline tools, then checks packaged runtime profiles. |

## Hot paths and confidence

| Suspected cost | Evidence | Change risk |
| --- | --- | --- |
| Idle LSFG GPU passes | The call graph proves beta is consumed only by per-output gamma and delta. The log records warm frames with no output. | Low when alpha history and barriers remain intact. Implemented and tested. |
| Swapchain pressure | The present worker serially acquires for every generated and native frame. The device log proves aggregate wait, with attribution per acquire class available in this branch. | High if scheduling, image ownership or semaphore lifetimes change. |
| Cold startup | Initial chain creation was about 4 s and DXBC preparation took under 0.1 s. Pipeline creation, image allocation, descriptor setup and a queue-idle wait all share the chain interval. | Measure before choosing persistent caching, off-thread preparation or cross-resolution resource reuse. |
| Native rendering | Long frames vary between GPU work, gaps waiting for command recording and first-use allocations. NVN replay and the separate encoder can each be limiting. | High for a scheduler or memory allocator rewrite without a correlated trace. |
| Thermal and performance hints | A platform error and missing ADPF session are verified in one log. The device's response after 30–60 minutes is unknown. | Preserve platform limits and compare thermal telemetry before adapting quality. |

Dynamic rendering and timeline synchronization already exist in vka_dev.c. Turnip also has a host timeline fallback with specific queue ordering constraints. Existing image residency, placed pool and pipeline prewarm logic should be measured in place. Future work on batched submission, timeline ownership or async compute needs an A/B trace and synchronization validation.
