# Spatch

**中文** | [English](README.en.md)

把 Sundial Lite 的物理景深，以及 SR 仅帧生成支持、GTAO 截图模式、XeGTAO
真正注入 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**，
输出新光影包 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1`。

## 注入功能列表

- **Sundial 景深算法**
- **SR 仅帧生成模式支持**
- **GTAO 截图模式**
- **XeGTAO**

## 使用方法

需要：Java 8+、官方 `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` 包、官方 `Sundial_Lite_v1.2.0.zip`。

1. 把 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1.jar` 放进 `shaderpacks/`，与上面两个包**同目录**。
2. 运行：

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1.jar"
   ```

   注入前会校验源包 9 个目标文件与 Sundial Lite 1.2.0 的校验值，对不上会拒绝执行。

可选参数：`-s` 源包路径、`-o` 输出目录、`--sundial` 指定官方 zip、`--overwrite` 覆盖输出、`--force` 跳过源包校验。

生成包内只包含原包文件与着色器改动/新增文件，不写入文档或许可；同名的 Iris 设置预设 `.txt` 从原包设置复制到 `shaderpacks/` 根目录（不进包内）。

默认输出目录名带版本后缀（`CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1/`），对应预设为 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1.txt`。用 `-o` 自定义输出目录时，预设名跟随自定义目录名。

## 许可说明

- 本仓库分发的**只是补丁**（注入片段与打补丁工具），不包含 Complementary Reimagined / Euphoria Patches 的任何代码或资源。
- 注入代码中，除来自 Sundial Lite 1.2.0（GPL-3.0）的景深算法外，其余部分全部由 AI 生成，不含其他第三方代码。
- 补丁生成的光影包属于 Modified Pack，**仅限本人本地使用，不可再分发**；想分享请分享本补丁，让对方下载必须文件来使用补丁生成。
- 景深代码遵循 Sundial Lite 的 GPL-3.0；生成的包仍受 Complementary License Agreement 1.8 与 Euphoria Patches License Agreement v1.1 约束。
- 致谢：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、
  [Complementary Reimagined](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)。
