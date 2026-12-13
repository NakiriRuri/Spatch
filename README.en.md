# Spatch — Sundial DoF patch

[中文](README.md) | **English**

Injects the Sundial Lite physical depth of field into
**Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**, producing the pack
`CR_r5.10.1+EP_1.11.7_Spatch`.

## Injected features

| Feature | Description |
|---|---|
| **Sundial DoF algorithm** | Physical thin-lens circle of confusion + CoC spread + scatter-as-gather in a single `composite3` pass; optional alongside the Legacy DoF. |
| **SR frame-generation-only support** | When the super-resolution pipeline runs frame generation only (no upscaling), DoF clamps and reprojects with the SR scale factor; identity fallback when SR is off. |
| **GTAO screenshot mode** | Screenshot-oriented preset of the high-quality ambient occlusion. |
| **XeGTAO** | High-quality ambient occlusion, switchable in the shader options. |

## Usage

Requires: Java 8+, the official `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` pack,
and the official `Sundial_Lite_v1.2.0.zip`.

1. Put `CR_r5.10.1+EP_1.11.7_Spatch_v1.1.jar` in `shaderpacks/`, next to both packs above.
2. Run:

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.1.jar"
   ```

   Before patching it verifies the five source files and the Sundial Lite 1.2.0 checksums; any
   mismatch aborts the patch.

3. In game: Shader Options → Camera → Depth of Field Settings → set `World Blur` to
   “Depth of Field” and `DOF Algorithm` to “Sundial 物理” (Sundial Physical).

Optional arguments: `-s` source pack, `-o` output folder, `--sundial` explicit official zip,
`--overwrite` replace output, `--force` skip the source check.

## License

- This repository distributes **only the patch** (injection fragments and the patcher tool). It
  contains no Complementary Reimagined / Euphoria Patches code or assets.
- Apart from the depth-of-field algorithm taken from Sundial Lite 1.2.0 (GPL-3.0), all injected
  code is AI-generated; no other third-party code is included.
- The generated pack is a Modified Pack and is **for your own local use only — do not
  redistribute it**. To share, share this patch and let others generate it from their own pack.
- The DoF code follows Sundial Lite's GPL-3.0; the generated pack remains bound by the
  Complementary License Agreement 1.8 and the Euphoria Patches License Agreement v1.1.
- Credits: [Sundial Lite](https://modrinth.com/shader/sundial-lite) (GeForceLegend),
  [Complementary Reimagined](https://www.complementary.dev), [Euphoria Patches](https://euphoriapatches.com).
