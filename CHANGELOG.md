# Changelog

## v1.3.99 预览版 — 2026-12-20（仅体验）

> 本版本仅作为体验预览，基于 dev4 参考包合并 WSR 改进。1.3.99 相对 1.3.1 的额外功能**不会继续随 Spatch 主线更新**（5.11 起会另行合并新的 WSR 改进）。产物 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99.jar`（独立 v1.3.99 预发布 Release，不替换 v1.3.1），输出包 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.99`。

### 相对 v1.3.1 的变化

- 保留 v1.3.1 的四项注入：Sundial 景深、SR 仅帧生成支持、GTAO 截图模式、XeGTAO。
- 合并 WSR 世界空间反射改进：形状/捕获表面反射、WSR 反射光照（含 lighting atlas）、半分辨率反射历史、反射日月、Voxy/DH 与 TAA/ACT 相关适配。
- 修复/适配：WSR captured ID 与 EP 材质/彩色光 ID 冲突（含 WSR 下花朵发光材质恢复）、形状首胜匹配、ACT 历史重置、DH 远景天空光、Voxy LOD 抖动、Cushion TAA 标记与 Atlas busy 回退、WSR 形状距离需求累积。
- 注入数据按官方源包 → dev4 重新生成：修改 61 个文件、新增 115 个文件，注入结果与 dev4 参考包 1141 个文件逐字节一致（生成/测试用官方源包与 Sundial Lite 1.2.0，详见发版说明）。

### 代码来源

- 上游 WSR 改进来自 Eclipse-Sol/ComplementaryReimagined 的 `wsr-fixes` 分支（合并基点 `62f9540`）。
- 本地合并线含额外修复与 dev4 适配（上游基线上的本地提交 `47d633b`、`a8e569d`、`6599bd0`，以及 dev3/EP 合并后的冲突修复与调试修复）；这些不属于上游官方内容。

### 可能存在的问题（仅体验）

- 完全镜面方块上 WSR 与 SSR 衔接处可能仍有少量黑块；根因未明，独立测试实例未复现。
- 开启 ACT 时，夜晚从一定高度俯视树叶/花朵/草等植被可能偶发一小块区域被完全点亮（随天空反射移动、随 ACT 距离改变）；根因未最终确认，未修复。
- DH/Voxy 仅在独立 Vibris 测试实例验证，正常 26.3 未全面实跑；Voxy 下热切光影可能触发渲染目标生命周期崩溃。

### 补丁机制

- Patcher 版本号 `1.3.99`，指纹扩至 65 个目标文件。
- 输出目录与同名预设沿用版本后缀（`_v<版本>`）；修复 `--force` 跳过源包校验时新文件漏拷问题，并统一补丁片段与参考包的换行格式。

## v1.3.1 — 2026-12-14（2026-12-20 更新输出命名）

相对 v1.3 的变更。产物 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1.jar`（附件同时保留在 v1.3 Release 中），输出包
`CR_r5.10.1+EP_1.11.7_Spatch_v1.3.1`。

### 注入调整

- 按更新后的 dev3 参考包重新生成注入片段：景深内核迁至 `shaders/lib/misc/sundialDof.glsl`（`composite3` 改为 include 调用），新增 `shaders/lib/lighting/xegtao.glsl`。
- 注入范围：修改 10 个文件（含 `realtime.properties`）、新增 6 个文件（`hqAo.glsl`、`xegtao.glsl`、`motionVectors.glsl`、`sundialDof.glsl`、`superResolution.glsl`、`superresolution.v3.json`）。
- 生成包不再写入任何文档（`PATCH_README.md`、设计文档）与 `LICENSES/`，只保留**原包文件 + 着色器改动/新增文件**；jar 也不再打包 docs。
- 保留 Iris 设置预设拷贝：从原包设置复制 `<输出包名>.txt` 到 `shaderpacks/` 根目录（不进包内）。
- 默认输出目录与同名预设改为带版本后缀（`_v<版本>`，由 `OUT_NAME + "_v" + VERSION` 生成）；`-o` 自定义输出名时预设跟随自定义名。

### 补丁机制

- 补丁片段生成改用 patience diff 并跳过参考包 `.work/` 备份，修正空白行/重复行错位；生成结果与 dev3 仅剩 `DOF_TECHNIQUE` 默认值（1，景深默认开启）与换行差异。
- Patcher 版本号 `1.3.1`，注入后自检补充 `sundialDof.glsl`、`xegtao.glsl`、`realtime.properties` 与 `DOF_TECHNIQUE` 菜单项检查；成功提示按 manifest 实际计数输出（`10 files patched, 6 files added`）。

## v1.3 — 2026-12-13

相对 v1.0 的变更。产物 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.jar`，输出包
`CR_r5.10.1+EP_1.11.7_Spatch`（当时无版本后缀）。

### 支持版本

- 源包升级为 **Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7**；Sundial Lite 仍要求官方 1.2.0。

### 新增注入

- **SR 仅帧生成支持**：新增 `shaders/superresolution.v3.json`（仅帧生成、`before composite4`）、
  `lib/misc/superResolution.glsl`、`lib/misc/motionVectors.glsl`；`composite3` 在 SR 下写运动矢量，
  `common.glsl` 在 `SR_ENABLE` 下 include SR 宏，`pipelineSettings` 改 RGBA16F / colortex17。
- **GTAO 截图模式**：`deferred1` 在静止且隐藏 GUI 时以 16×10 地平线采样累积到 `colortex16`，
  各 pass 的 `RENDERTARGETS` 按 `HQ_AO` 切换；新增 `hqAo.glsl` 与 `HQ_AO` 设置。
- **XeGTAO**：`deferred1` 内逐像素地平线 AO（4×3 / 6×4 / 8×6 四档）与白色调试图；含 XeGTAO 调试视图修复。
- 摄像机页新增 `GTAO 截图模式`、`XeGTAO` 下拉与 `XeGTAO 设置` 子页；中英文案同步。
- 景深内核同步 5.10.1 移植版：SR 兼容层恒等回退、DH/Voxy 深度与重投影；`DOF_TECHNIQUE` 默认仍为 Sundial 物理。

### 补丁机制

- 数据驱动：`patch/specs/*.spec`（偏移片段）+ `patch/files/*`（新文件）+ 两份 manifest，由
  `.work/genspecs.mjs` 从原包与参考包的行级差异生成；jar 只带补丁自身改写的行，不含原版文件内容。
- 指纹扩到 9 个目标文件（r5.10.1 + EP1.11.7 原始 SHA-1），Sundial Lite 仍校验 1.2.0 三值。
- 输出目录只放打好的完整包与文档/许可，不再生成旧包备份 zip（v1.3.1 起不再写入文档/许可）。
- 生成时总是把官方包对应的 Iris 设置预设拷贝为输出同名 `.txt`（覆盖已有文件）。
- 重复注入检测（`DoWorldBlurSundial`、`hqAo.glsl`）与注入后自检（SR include、motion-vector 写入、
  HQ_AO/XeGTAO 标记、colortex 格式、菜单项与文案、`superresolution.v3.json` 的 `schema_version`）。
