# Spatch — Sundial 景深补丁

**中文** | [English](README.en.md)

把 Sundial Lite 的物理景深注入 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**，
输出新光影包 `CR_r5.10.1+EP_1.11.7_Spatch`。

## 注入功能列表

| 功能 | 说明 |
|---|---|
| **Sundial 景深算法** | 物理薄透镜弥散圆 + CoC spread + scatter-as-gather，合并进 `composite3` 单 pass，可选算法与 Legacy 景深并存。 |
| **SR 仅帧生成模式支持** | 超分辨率管线只开帧生成、不做放大时，景深按 SR 缩放系数正确取整与重投影；未启用 SR 时自动恒等回退。 |
| **GTAO 截图模式** | 高质量环境光遮蔽的截图专用档，用于出图。 |
| **XeGTAO** | 高质量环境光遮蔽算法，可在光影设置里切换。 |

## 使用方法

需要：Java 8+、官方 `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` 包、官方 `Sundial_Lite_v1.2.0.zip`。

1. 把 `CR_r5.10.1+EP_1.11.7_Spatch_v1.1.jar` 放进 `shaderpacks/`，与上面两个包**同目录**。
2. 运行：

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.1.jar"
   ```

   注入前会校验源包 5 个目标文件与 Sundial Lite 1.2.0 的校验值，对不上就拒绝。

3. 游戏内：光影设置 → 摄像机 → 景深设置 → `视界模糊类型` 选“景深”，`景深算法` 选“Sundial 物理”。

可选参数：`-s` 源包路径、`-o` 输出目录、`--sundial` 指定官方 zip、`--overwrite` 覆盖输出、`--force` 跳过源包校验。

## 许可说明

- 本仓库分发的**只是补丁**（注入片段与打补丁工具），不包含 Complementary Reimagined / Euphoria Patches 的任何代码或资源。
- 注入代码中，除来自 Sundial Lite 1.2.0（GPL-3.0）的景深算法外，其余部分全部由 AI 生成，不含其他第三方代码。
- 补丁生成的光影包属于 Modified Pack，**仅限本人本地使用，不可再分发**；想分享请分享本补丁，让对方用自己的原包生成。
- 景深代码遵循 Sundial Lite 的 GPL-3.0；生成的包仍受 Complementary License Agreement 1.8 与 Euphoria Patches License Agreement v1.1 约束。
- 致谢：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、
  [Complementary Reimagined](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)。
