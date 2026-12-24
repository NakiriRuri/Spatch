# Spatch

[中文](README.md) | **English**

Injects the Sundial Lite physical depth of field — plus SR frame-generation-only
support, the GTAO screenshot mode and XeGTAO — into
**Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.8**, producing the pack
`CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2`.

## Injected features

- **Sundial DoF algorithm**
- **SR frame-generation-only support**
- **GTAO screenshot mode**
- **XeGTAO**

## Usage

Requires: Java 8+, the official `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.8` pack,
and the official `Sundial_Lite_v1.2.0.zip`.

1. Put `CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.jar` in `shaderpacks/`, next to both packs above.
2. Run:

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.jar"
   ```

   Before patching it verifies nine source files and the Sundial Lite 1.2.0 checksums; any
   mismatch aborts the patch.

Optional arguments: `-s` source pack, `-o` output folder, `--sundial` explicit official zip,
`--overwrite` replace output, `--force` skip the source check.

The generated pack contains only original pack files plus patched/added shader files — no docs or licenses are written into it. The same-named Iris settings preset `.txt` is copied from the source pack to the `shaderpacks/` root (outside the pack).

The default output folder carries a version suffix (`CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2/`), and its Iris preset is copied as `CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.txt`. With `-o <output folder>`, the preset name follows the custom output folder name.

## License

- This repository distributes **only the patch** (injection fragments and the patcher tool); it contains no Complementary Reimagined / Euphoria Patches code.
- The depth-of-field algorithm code comes from Sundial Lite 1.2.0 (GPL-3.0); the other injected features were implemented by AI.
- The output shader pack is a modified pack; **do not redistribute it**.

## Acknowledgements

- Shaders and code sources: [Sundial Lite](https://modrinth.com/shader/sundial-lite) (GeForceLegend), [Complementary](https://www.complementary.dev), [Euphoria Patches](https://euphoriapatches.com).
- Automated test instance: [Vibris](https://github.com/Luna5ama/Vibris) (mod and MCP tooling).
- The `deepseek-v4.1-flash 1214` model of DeepSeek Harness (code analysis, fixes, testing, and documentation/release work).
