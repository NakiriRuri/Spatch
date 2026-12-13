# Spatch — Sundial DoF patch

[中文](README.md) | **English**

Injects the Sundial Lite physical depth of field — plus SR frame-generation-only
support, the GTAO screenshot mode and XeGTAO — into
**Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**, producing the pack
`CR_r5.10.1+EP_1.11.7_Spatch`.

## Injected features

| Feature | Description |
|---|---|
| **Sundial DoF algorithm** | Physical thin-lens circle of confusion + CoC spread + scatter-as-gather in a single `composite3` pass; switch between Legacy and Sundial in `DOF Algorithm` (Sundial is the default). |
| **SR frame-generation-only support** | Ships `superresolution.v3.json` (frame generation only, `before composite4`), the SR scale macros and the motion-vector pass; Sundial DoF clamps and reprojects with the SR scale factor and falls back to identity when SR is off. |
| **GTAO screenshot mode** | While the camera is still and the GUI is hidden, accumulates a high-quality 16×10-sample AO (`HQ_AO`); off by default, meant for screenshots. |
| **XeGTAO** | Per-pixel horizon-based ambient occlusion with four quality levels (4×3 / 6×4 / 8×6) and a debug view; off by default. |

## Usage

Requires: Java 8+, the official `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` pack,
and the official `Sundial_Lite_v1.2.0.zip`.

1. Put `CR_r5.10.1+EP_1.11.7_Spatch_v1.2.jar` in `shaderpacks/`, next to both packs above.
2. Run:

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.2.jar"
   ```

   Before patching it verifies nine source files and the Sundial Lite 1.2.0 checksums; any
   mismatch aborts the patch.

3. In game: Shader Options → Camera → `Depth of Field Settings` set `World Blur` to
   “Depth of Field” and `DOF Algorithm` to “Sundial 物理” (Sundial Physical). AO options also
   live on the Camera page: `GTAO Screenshot Mode`, `XeGTAO` and the `XeGTAO Settings` subpage.

Optional arguments: `-s` source pack, `-o` output folder, `--sundial` explicit official zip,
`--overwrite` replace output, `--force` skip the source check.

## What gets injected

- Nine modified files: `program/composite3.glsl`, `program/deferred1.glsl`,
  `lib/shaderSettings/composite3.glsl`, `lib/shaderSettings/deferred1.glsl`,
  `lib/pipelineSettings.glsl`, `lib/common.glsl`, `shaders.properties`, `lang/en_US.lang`,
  `lang/zh_CN.lang`.
- Four new files: `lib/lighting/hqAo.glsl`, `lib/misc/motionVectors.glsl`,
  `lib/misc/superResolution.glsl`, `superresolution.v3.json`.
- The patch ships only small offset-based fragments — the added/rewritten lines of the patch
  itself — never the contents of the original pack.

## License

- This repository distributes **only the patch** (injection fragments and the patcher tool). It
  contains no Complementary Reimagined / Euphoria Patches code or assets.
- The GTAO screenshot mode, XeGTAO and the SR pipeline sharing/plumbing are AI-written; the DoF
  algorithm and its UI plumbing derive from Sundial Lite 1.2.0 (GPL-3.0).
- The generated pack is a Modified Pack and is **for your own local use only — do not
  redistribute it**. To share, share this patch and let others generate it from their own pack.
- The DoF code follows Sundial Lite's GPL-3.0; the generated pack remains bound by the
  Complementary License Agreement 1.8 and the Euphoria Patches License Agreement v1.1.
- Credits: [Sundial Lite](https://modrinth.com/shader/sundial-lite) (GeForceLegend),
  [Complementary Reimagined](https://www.complementary.dev), [Euphoria Patches](https://euphoriapatches.com).
