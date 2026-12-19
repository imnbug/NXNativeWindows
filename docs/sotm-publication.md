# SOTM compatibility work: review draft

This is an experimental, build-specific compatibility candidate for Five Nights at Freddy's: Secret of the Mimic, version 1.0.0 (title ID `01000D60248D6000`, main build `196339c0bade07c3b11aa8c2646d8183`). The working base is `imnbug/NXNativeWindows` commit `269d61ff974b2e8e073d7357466ae130c3f6812f`. The source game, extracted assets, keys, SDK and IPA are not distributed here.

## Reproduction status

The configuration was tested by the project owner on an iPad Air 5 with an Apple M1 and 8 GB RAM. The precise iPadOS version has not been verified. This branch is a review candidate, not a verified recipe for reproducing the last working IPA: the tested build also involved local build-system and shader-chain changes that are not included here. Follow the base repository's build documentation for its prerequisites; do not assume its unmodified build produces an equivalent binary. A clean build and device run are still needed to establish which local changes are required.

The profile caps Unreal's virtual address space at 3072 MiB. The tested environment used:

```text
DM_ALIAS_SIZE=0x118000000
DM_SVC=1
DM_TOUCH_LOOK=relative
DM_LOOK_SENS=1.85
DM_LOOK_Y_RATIO=0.75
DM_LOOK_ANTIDEADZONE=0.12
DM_LOOK_GRAB_SCALE=0.85
DM_LOOK_JITTER=0.05
```

`DM_SVC` is diagnostic. The touch settings are personal preferences and require the custom touch changes. The necessity of the alias override has not been independently tested. The experimental arena cache defaults to 256 MiB and changes shared graphics behavior; it needs broader regression testing. The 60 FPS target is experimental.

## Safety and limitations of changes

The host allocator entry and profile hooks are specific to the listed main build. The null guard avoids an observed null access, but its cause and the correctness of skipping that operation are unproven. Do not treat it as a root-cause fix. TEXTRACE records diagnostic information and is not included as a fix. The game has not been demonstrated stable across the entire campaign or on untested devices.

See [the game note](../dm/games/01000D60248D6000/README.md) for test observations and authorship. All contribution candidates require source and licensing review, including review of the small original-instruction assertions in `patches.py`, before publication. No full game modules, original or rewritten binaries, assets, shaders, keys, certificates, provisioning profiles, saves, private paths or personal identifiers should be added.

## Proposed review order

1. Discuss the allocator/profile approach and the unresolved null access with maintainers.
2. Review the shared Metal arena changes separately, including their behavior on other games.
3. Consider 60 FPS support as a separate optional change.
4. Discuss relative touch controls independently from SOTM compatibility.
5. Review local build changes separately; they are not included in this candidate.

The base repository is MIT licensed. Preserve its license and notices. This work involved substantial ChatGPT and OpenAI Codex assistance in technical research, code generation, log analysis, ARM64 disassembly, proposed fixes and documentation. The user directed the project, performed builds and device tests, reported results, made design decisions and tuned controls. Not all AI-generated code has received independent expert review.
