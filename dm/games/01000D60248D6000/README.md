# Five Nights at Freddy's: Secret of the Mimic

Status: experimental iPad bring-up. The user tested version 1.0.0 on an iPad Air 5 (Apple M1, 8 GB); the precise iPadOS version has not been verified. No Mac gameplay test or complete campaign validation is claimed. The tested main build ID is `196339c0bade07c3b11aa8c2646d8183`. This profile and its patches are build-specific.

## Configuration and open questions

The provisional profile requests a 3072 MiB Unreal virtual address space. The tested environment set `DM_ALIAS_SIZE=0x118000000`; whether each setting is independently required remains to be established. `DM_SVC=1` records memory-system-call diagnostics and is not a compatibility fix.

A build-specific patch and host hook replace the game's FMallocBinned3 construction with the host allocator. The profile also contains an experimental null guard. It avoids an observed null access, but its underlying cause and the correctness of skipping that operation remain unproven. The 60 FPS target and limiter changes are experimental and should be reviewed separately.

The custom iOS controls add relative camera movement and sprint behavior. The user's tested sensitivity and dead-zone values are preferences, not established requirements. Texture tracing is diagnostic and is not a fix.

## Observations

A shader-build log reported 20,300 shaders processed successfully. A docked run's first 299 frame intervals reported frame-time p50 16.68 ms, p95 18.23 ms and maximum 104.53 ms; GPU p50 1.06 ms and p95 10.17 ms over 292 samples. The same report recorded a footprint of 808 MiB and six dropped frames over 279 displayed frames. These are startup-window measurements, not a controlled benchmark or evidence for the entire game.

The tester separately reports 55–60 FPS in Big Top minigames in handheld mode and roughly 40–52 FPS in demanding docked scenes. These observations were made in different scenes and are not a direct comparison. Crashes and long-term stability remain open.

## Credits and AI assistance

Built on nxnative by seedds and contributors and the NXNativeWindows fork by ZenvyZenshiro and contributors; see the repository license. ChatGPT and OpenAI Codex contributed substantially to research, code generation, log analysis, ARM64 disassembly, proposed fixes and documentation. The user directed the work, ran builds, tested on hardware, provided results, made design decisions and adjusted controls. Not all AI-generated code has been independently reviewed by an expert developer.
