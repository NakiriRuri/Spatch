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

- 本仓库只分发**补丁**（注入片段与打补丁工具），不含 Complementary Reimagined / Euphoria Patches 的任何代码或资源。
- 景深算法及 UI 接线衍生自 Sundial Lite 1.2.0（GPL-3.0）；SR 仅帧生成支持、GTAO 截图模式、XeGTAO 及管线接线为 AI 原创重写，不含其他第三方代码。
- 生成的输出包属于 Modified Pack，**仅限本人本地使用，不可再分发**；想分享请分享本补丁。景深代码按 GPL-3.0 分发，输出包仍受 Complementary License Agreement 1.8 与 Euphoria Patches License Agreement v1.1 约束。

## 致谢

- 光影与代码来源：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、[Complementary Reimagined](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)。
- 自动测试实例：[Vibris](https://github.com/Luna5ama/Vibris)（模组与 MCP 工具）、[Iris](https://github.com/Luna5ama/Iris)（vibris.2 构建）、Sodium、Fabric Loader 与 Fabric API、Dragonwell JDK 25，以及测试中用于覆盖不同渲染路径的 Distant Horizons、IrisAdditions 与 Voxy。
- 模型：DeepSeek Harness 的 `deepseek-flash` 模型（各轮会话的代码分析、修复、测试与文档/发版工作）。
