# Spatch（v1.3.99 预览版）

**中文** | [English](README.en.md)

> **仅作体验的预览版。** 本版本把 WSR 相关改进合并进 v1.3.1 的移植基础，并基于 dev4 参考包重新生成注入数据。1.3.99 相对 1.3.1 多出的功能不会继续随 Spatch 主线更新（5.11 起会另行合并新的 WSR 改进）；日常使用请以主线版本为准。

把 Sundial Lite 的物理景深，以及 SR 仅帧生成支持、GTAO 截图模式、XeGTAO，连同 WSR 改进，注入 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**，输出新光影包 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99`。

## 相对 v1.3.1

- 保留 v1.3.1 的注入：**Sundial 景深算法**、**SR 仅帧生成模式支持**、**GTAO 截图模式**、**XeGTAO**。
- 合并 WSR（World-Space Reflections）世界空间反射改进：形状/捕获表面反射、WSR 反射光照（含 lighting atlas）、半分辨率反射历史、反射日月、Voxy/DH 与 TAA/ACT 相关适配。
- 修复/适配：WSR captured ID 与 EP 材质/彩色光 ID 冲突（含本预览版额外修复的 WSR 下花朵发光材质）、门/活板门等形状首胜匹配、ACT 历史在 `FROZEN_TIME` 下被重置、DH 远景天空光、Voxy LOD 亚像素抖动、Cushion TAA 标记与 Atlas busy 回退、WSR 形状距离需求累积。

### 代码来源

- WSR 改进来自 [Eclipse-Sol/ComplementaryReimagined](https://github.com/Eclipse-Sol/ComplementaryReimagined) 的 `wsr-fixes` 分支（合并基点 `62f9540`）。
- 本地合并线在其上包含额外修复与 dev4 适配（例如上游基线上的本地提交 `47d633b`、`a8e569d`、`6599bd0`，以及 dev3/EP 合并后的冲突修复与调试修复）；这些不属于上游 `wsr-fixes` 的官方内容。

### 可能存在的问题（仅体验）

- 正常 26.3 实机在完全镜面方块上，WSR 与 SSR 衔接处可能仍出现少量黑块；根因未明，独立测试环境未复现。
- 开启 ACT（Advanced Color Tracing）时，夜晚在离地一定高度俯视树叶、花朵、草等植被，可能偶发一小块区域被完全点亮；该亮块会随天空反射同步移动，改变 ACT 距离会改变出现位置。根因未最终确认，本版本未修复。
- DH/Voxy 相关内容只在独立 Vibris 测试实例验证，正常 26.3 未全面实跑；Voxy 下热切光影可能触发上游的渲染目标生命周期崩溃。

## 使用方法

需要：Java 8+、官方 `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7` 包、官方 `Sundial_Lite_v1.2.0.zip`。

1. 把 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.jar` 放进 `shaderpacks/`，与上面两个包**同目录**。
2. 运行：

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.jar"
   ```

   注入前会校验源包 65 个目标文件与 Sundial Lite 1.2.0 的校验值，对不上会拒绝执行。

可选参数：`-s` 源包路径、`-o` 输出目录、`--sundial` 指定官方 zip、`--overwrite` 覆盖输出、`--force` 跳过源包校验。

生成包内只包含原包文件与着色器改动/新增文件，不写入文档或许可；同名的 Iris 设置预设 `.txt` 从原包设置复制到 `shaderpacks/` 根目录（不进包内）。

默认输出目录名带版本后缀（`CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99/`），对应预设为 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.txt`。用 `-o` 自定义输出目录时，预设名跟随自定义目录名。

## 许可说明

- 本仓库只分发**补丁**（注入片段与打补丁工具），不含 Complementary Reimagined / Euphoria Patches 的任何代码或资源。
- 景深算法及 UI 接线衍生自 Sundial Lite 1.2.0（GPL-3.0）；WSR 相关合入代码来自 `wsr-fixes` 及本地后续修复；其余注入内容（SR 仅帧生成支持、GTAO 截图模式、XeGTAO 及管线接线）为 AI 原创重写。
- 生成的输出包属于 Modified Pack，**仅限本人本地使用，不可再分发**；想分享请分享本补丁。景深代码按 GPL-3.0 分发，输出包仍受 Complementary License Agreement 1.8 与 Euphoria Patches License Agreement v1.1 约束。

## 致谢

- 光影与代码来源：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、[Complementary Reimagined](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)、[Eclipse-Sol/ComplementaryReimagined](https://github.com/Eclipse-Sol/ComplementaryReimagined) 的 `wsr-fixes` 分支。
- 自动测试实例：[Vibris](https://github.com/Luna5ama/Vibris)（模组与 MCP 工具）、[Iris](https://github.com/Luna5ama/Iris)（vibris.2 构建）、Sodium、Fabric Loader 与 Fabric API、Dragonwell JDK 25，以及测试中用于覆盖不同渲染路径的 Distant Horizons、IrisAdditions 与 Voxy。
- 模型：DeepSeek Harness 的 `deepseek-flash` 模型（各轮会话的代码分析、修复、测试与文档/发版工作）。
