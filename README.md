# Spatch — Sundial 景深补丁

**中文** | [English](README.en.md)

把 Sundial Lite 的物理景深，以及 SR 仅帧生成支持、GTAO 截图模式、XeGTAO
真正注入 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**，
输出新光影包 `CR_r5.10.1+EP_1.11.7_Spatch`。

## 注入功能列表

| 功能 | 说明 |
|---|---|
| **Sundial 景深算法** | 物理薄透镜弥散圆 + CoC spread + scatter-as-gather，合并进 `composite3` 单 pass，可用 `景深算法` 在 Legacy 与 Sundial 物理之间切换（默认 Sundial 物理）。 |
| **SR 仅帧生成模式支持** | 内置 `superresolution.v3.json`（仅帧生成、`before composite4`）、SR 缩放系数宏与运动矢量 pass；ST 景深按 SR 缩放系数取整与重投影，未启用 SR 时自动恒等回退。 |
| **GTAO 截图模式** | 静止且隐藏 GUI 时用 16×10 地平线采样累积高质量 AO（`HQ_AO`），出图专用，默认关闭。 |
| **XeGTAO** | 逐像素地平线环境光遮蔽，四档（4×3 / 6×4 / 8×6），带白色调试图，默认关闭。 |

## 使用方法

需要：Java 8+、官方 `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` 包、官方 `Sundial_Lite_v1.2.0.zip`。

1. 把 `CR_r5.10.1+EP_1.11.7_Spatch_v1.2.jar` 放进 `shaderpacks/`，与上面两个包**同目录**。
2. 运行：

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.2.jar"
   ```

   注入前会校验源包 9 个目标文件与 Sundial Lite 1.2.0 的校验值，对不上就拒绝。

3. 游戏内：光影设置 → 摄像机 → `景深设置` 里选 `视界模糊类型 = 景深`、`景深算法 = Sundial 物理`；
   AO 相关选项也在摄像机页：`GTAO 截图模式`、`XeGTAO` 与 `XeGTAO 设置` 子页。

可选参数：`-s` 源包路径、`-o` 输出目录、`--sundial` 指定官方 zip、`--overwrite` 覆盖输出、`--force` 跳过源包校验。

## 注入内容

- 修改 9 个文件：`program/composite3.glsl`、`program/deferred1.glsl`、
  `lib/shaderSettings/composite3.glsl`、`lib/shaderSettings/deferred1.glsl`、
  `lib/pipelineSettings.glsl`、`lib/common.glsl`、`shaders.properties`、`lang/en_US.lang`、`lang/zh_CN.lang`。
- 新增 4 个文件：`lib/lighting/hqAo.glsl`、`lib/misc/motionVectors.glsl`、
  `lib/misc/superResolution.glsl`、`superresolution.v3.json`。
- 补丁以“偏移 + 替换文本”的小片段分发，只带补丁自身新增/改写的行，不带原版文件内容。

## 许可说明

- 本仓库分发的**只是补丁**（注入片段与打补丁工具），不包含 Complementary Reimagined / Euphoria Patches 的任何代码或资源。
- 注入代码中，除来自 Sundial Lite 1.2.0（GPL-3.0）的景深算法外，其余部分全部由 AI 生成，不含其他第三方代码。
- 补丁生成的光影包属于 Modified Pack，**仅限本人本地使用，不可再分发**；想分享请分享本补丁，让对方用自己的原包生成。
- 景深代码遵循 Sundial Lite 的 GPL-3.0；生成的包仍受 Complementary License Agreement 1.8 与 Euphoria Patches License Agreement v1.1 约束。
- 致谢：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、
  [Complementary Reimagined](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)。
