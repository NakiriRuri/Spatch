# Changelog

## v1.3 — 2026-12-13

相对 v1.0 的变更。产物 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.jar`，输出包
`CR_r5.10.1+EP_1.11.7_Spatch`。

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
- 输出目录只放打好的完整包与文档/许可，不再生成旧包备份 zip。
- 生成时总是把官方包对应的 Iris 设置预设拷贝为输出同名 `.txt`（覆盖已有文件）。
- 重复注入检测（`DoWorldBlurSundial`、`hqAo.glsl`）与注入后自检（SR include、motion-vector 写入、
  HQ_AO/XeGTAO 标记、colortex 格式、菜单项与文案、`superresolution.v3.json` 的 `schema_version`）。
