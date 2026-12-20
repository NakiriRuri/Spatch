# Spatch (v1.3.99 preview)

[中文](README.md) | **English**

> **Preview build for evaluation only.** This release folds WSR-related improvements into the v1.3.1 porting base and regenerates the injection data against the dev4 reference pack. The extra WSR functionality in 1.3.99 will not be maintained as part of the regular Spatch line (new WSR improvements from 5.11 onward are tracked separately); use the regular releases for everyday use.

Injects the Sundial Lite physical depth of field — plus SR frame-generation-only support, the GTAO screenshot mode and XeGTAO — together with the WSR improvements into **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**, producing `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99`.

## Changes since v1.3.1

- Keeps the v1.3.1 injections: **Sundial DoF algorithm**, **SR frame-generation-only support**, **GTAO screenshot mode**, **XeGTAO**.
- Merges WSR (World-Space Reflections) improvements: shape/captured-surface reflections, WSR reflection lighting (including the lighting atlas), half-resolution reflection history, reflected sun/moon, and Voxy/DH/TAA/ACT adaptations.
- Fixes/adaptations: WSR captured IDs clashing with EP material/colored-light IDs (including an extra preview fix for emissive flowers under WSR), first-wins shape matching for doors/trapdoors, ACT history being reset under `FROZEN_TIME`, DH distant sky light, Voxy LOD sub-pixel jitter, Cushion TAA markers and Atlas busy fallback, WSR shape distance demand accumulation.

### Code sources

- The WSR improvements come from the `wsr-fixes` branch of [Eclipse-Sol/ComplementaryReimagined](https://github.com/Eclipse-Sol/ComplementaryReimagined) (merge base `62f9540`).
- The local merge line adds further fixes and dev4 adaptations on top (e.g. local commits `47d633b`, `a8e569d`, `6599bd0` on the upstream base, plus conflict and debugging fixes after merging with dev3/EP); these are not official upstream `wsr-fixes` content.

### Known / possible issues (preview only)

- On the normal 26.3 instance, fully mirror-like blocks may still show small black patches at the WSR/SSR handoff; the root cause is unknown and was not reproduced in the standalone test instance.
- With ACT (Advanced Color Tracing) enabled, looking down at foliage (leaves, flowers, grass) from some height at night may occasionally fully light up a small region; the patch moves with sky reflections and changes position with the ACT distance. Root cause is not yet confirmed and it is not fixed here.
- DH/Voxy work was verified only in the standalone Vibris test instance, not fully in normal 26.3; switching shaders at runtime with Voxy may crash in upstream render-target lifetime handling.

## Usage

Requires: Java 8+, the official `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` pack, and the official `Sundial_Lite_v1.2.0.zip`.

1. Put `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.jar` in `shaderpacks/`, next to both packs above.
2. Run:

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.jar"
   ```

   Before patching it verifies 65 source files and the Sundial Lite 1.2.0 checksums; any mismatch aborts the patch.

Optional arguments: `-s` source pack, `-o` output folder, `--sundial` explicit official zip, `--overwrite` replace output, `--force` skip the source check.

The generated pack contains only original pack files plus patched/added shader files — no docs or licenses are written into it. The same-named Iris settings preset `.txt` is copied from the source pack to the `shaderpacks/` root (outside the pack). The default output folder carries a version suffix (`CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99/`), and its preset is copied as `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.txt`. With `-o <output folder>`, the preset name follows the custom output folder name.

## License

- This repository distributes **only the patch** (injection fragments and the patcher tool); it contains no Complementary Reimagined / Euphoria Patches code or assets.
- The DoF algorithm and its UI plumbing derive from Sundial Lite 1.2.0 (GPL-3.0); the WSR-related merged code comes from `wsr-fixes` and later local fixes; the remaining injections (SR frame-generation-only support, GTAO screenshot mode, XeGTAO and pipeline plumbing) are original AI-written rewrites.
- The generated pack is a Modified Pack, **for local use only — do not redistribute it**. To share, share this patch. The DoF code is distributed under GPL-3.0; the generated pack remains bound by the Complementary License Agreement 1.8 and the Euphoria Patches License Agreement v1.1.

## Acknowledgements

- Shaders and code sources: [Sundial Lite](https://modrinth.com/shader/sundial-lite) (GeForceLegend), [Complementary Reimagined](https://www.complementary.dev), [Euphoria Patches](https://euphoriapatches.com), and the `wsr-fixes` branch of [Eclipse-Sol/ComplementaryReimagined](https://github.com/Eclipse-Sol/ComplementaryReimagined).
- Automated test instance: [Vibris](https://github.com/Luna5ama/Vibris) (mod and MCP tooling), [Iris](https://github.com/Luna5ama/Iris) (vibris.2 build), Sodium, Fabric Loader and Fabric API, and Dragonwell JDK 25; plus Distant Horizons, IrisAdditions and Voxy for covering additional rendering paths in testing.
- Model: DeepSeek Harness's `deepseek-flash` model (code analysis, fixes, testing, and documentation/release work across the sessions).
