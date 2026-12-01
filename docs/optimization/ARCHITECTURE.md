# Architecture

| Subsystem | Source and data flow |
| --- | --- |
| Launch and profiles | Android launcher under android/app selects a game, loads its generated runtime profile and starts the native host through JNI. Gradle uses its full nxGames list to package assets. |
| Guest execution | dm/tools/patch_nso.py rewrites a dumped ARM64 executable for the host. dm/host/loader.c and entry.S load and enter guest ARM64 code directly. dm/host implements Horizon system calls and SDK services. |
| Rendering | dm/gfx/vk_android/vka_worker.c and vka_enc.c replay NVN work. vka_exec.c submits command buffers. vka_mem.c and vka_tex*.c manage memory and image lifetimes. |
| Shaders and pipelines | dm/gfx/tools translates game shader libraries ahead of time. vka_cache.c and the pipeline prewarm code reuse driver pipeline data. LSFG DXBC translation is a distinct runtime path in lsfg_dxbc.cpp. |
| Presentation | vka_present.c drives the Android swapchain on a dedicated thread. Native surface rate votes and WindowManager preferences can influence the panel. Display timing measures refresh and reports presented IDs. |
| Frame generation | vka_framegen.c loads a validated LSFG shader set, updates source history, and submits compute on the rendering queue. lsfg_pacer.c and vka_fg_pace.h select the output count and interval. lsfg_chain.c records the compute passes. |
| Scaling and thermal | The Vulkan replay owns resolution scaling. vka_perf.c observes thermal state and reports frame work to ADPF where the device supports sessions. |
| Build and delivery | The distribution repository applies fg.patch to the upstream tag, builds an ARM64 host with Gradle, CMake and Android NDK, stages the offline tools, then checks packaged runtime profiles. |
