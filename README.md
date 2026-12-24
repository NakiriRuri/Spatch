# Spatch

**中文** | [English](README.en.md)

把 Sundial Lite 的物理景深，以及 SR 仅帧生成支持、GTAO 截图模式、XeGTAO
真正注入 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.8**，
输出新光影包 `CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2`。

## 注入功能列表

- **Sundial 景深算法**
- **SR 仅帧生成模式支持**
- **GTAO 截图模式**
- **XeGTAO**

## 使用方法

需要：Java 8+、官方 `ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.8` 包、官方 `Sundial_Lite_v1.2.0.zip`。

1. 把 `CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.jar` 放进 `shaderpacks/`，与上面两个包**同目录**。
2. 运行：

   ```bash
   java -jar "CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.jar"
   ```

   注入前会校验源包 9 个目标文件与 Sundial Lite 1.2.0 的校验值，对不上会拒绝执行。

可选参数：`-s` 源包路径、`-o` 输出目录、`--sundial` 指定官方 zip、`--overwrite` 覆盖输出、`--force` 跳过源包校验。

生成包内只包含原包文件与着色器改动/新增文件，不写入文档或许可；同名的 Iris 设置预设 `.txt` 从原包设置复制到 `shaderpacks/` 根目录（不进包内）。

默认输出目录名带版本后缀（`CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2/`），对应预设为 `CR_r5.10.1+EP_1.11.8_Spatch_v1.3.2.txt`。用 `-o` 自定义输出目录时，预设名跟随自定义目录名。

## 许可说明

- 本仓库只分发**补丁**（注入片段与打补丁工具），不含 Complementary Reimagined / Euphoria Patches 代码。
- 景深算法代码来自 Sundial Lite 1.2.0（GPL-3.0）；其余注入的功能由 AI 完成。
- 输出的光影包属于魔改包，**请勿分发**。

## 致谢

- 光影与代码来源：[Sundial Lite](https://modrinth.com/shader/sundial-lite)（GeForceLegend）、[Complementary](https://www.complementary.dev)、[Euphoria Patches](https://euphoriapatches.com)。
- 自动测试实例：[Vibris](https://github.com/Luna5ama/Vibris)（模组与 MCP 工具）。
- DeepSeek Harness 的 `deepseek-v4.1-flash 1214` 模型（代码分析、修复、测试与文档/发版工作）。
