# Changelog

## v1.3 — 2026-12-13

按用户更新后的 dev3 参考包重新生成注入片段，产物 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.jar`。

- 同步 dev3 的 XeGTAO 白色调试视图修复：先算 `xeAoFinal = pow(clamp01(xeAo), SSAO_I * 0.004)`，
  `XEGTAO_DEBUG == 2` 时调试视图取真实 XeGTAO 项，`XEGTAO > 0` 时再写入 `ssao`。
- 其余注入内容与 v1.2 相同；仅 `patch/specs/shaders__program__deferred1.glsl.spec` 变化。
- 已发版：tag `v1.3`，附 `CR_r5.10.1+EP_1.11.7_Spatch_v1.3.jar`。

## v1.2 — 2026-12-13

把 **SR 仅帧生成支持、GTAO 截图模式、XeGTAO** 真正注入补丁（v1.1 的注入只含 Sundial 景深）。
产物：`CR_r5.10.1+EP_1.11.7_Spatch_v1.3.jar`，输出包 `CR_r5.10.1+EP_1.11.7_Spatch`。

### 新增注入

- SR 仅帧生成：新增 `shaders/superresolution.v3.json`（仅帧生成、`before composite4`）、
  `lib/misc/superResolution.glsl`、`lib/misc/motionVectors.glsl`；`composite3` 在 SR 下写运动矢量，
  `common.glsl` 在 `SR_ENABLE` 下 include SR 宏；`pipelineSettings` 改 RGBA16F / colortex17。
- GTAO 截图模式：`deferred1` 在静止且隐藏 GUI 时以 16×10 地平线采样累积到 `colortex16`，
  各 pass 的 `RENDERTARGETS` 按 `HQ_AO` 切换；`hqAo.glsl` 与 `HQ_AO` 设置。
- XeGTAO：逐像素地平线 AO（4×3 / 6×4 / 8×6 四档）与白色调试图，`deferred1` 内实现。
- 摄像机页新增 `GTAO 截图模式`、`XeGTAO` 下拉与 `XeGTAO 设置` 子页；中英文案同步。
- 景深默认仍为 Sundial 物理（`DOF_TECHNIQUE 1`），dev3 参考包的 `0` 未照搬。

### 补丁机制

- 输出目录只放打好的完整包与文档/许可，不再生成 `DOF_BACKUP_pre_spatch_*.zip` 旧包备份。
- 改为数据驱动：`patch/specs/*.spec`（偏移片段）+ `patch/files/*`（新文件）+ 两份 manifest，
  由 `.work/genspecs.mjs` 从原包与参考包的行级差异生成；jar 只带补丁自身改写的行。
- 指纹扩到 9 个目标文件（r5.10.1 + EP1.11.7 原始 SHA-1），Sundial Lite 仍校验 1.2.0 三值。
- 重复注入检测：`DoWorldBlurSundial`、`hqAo.glsl` 命中即拒绝并提示已打过补丁。
- 注入后自检：SR include、motion-vector 写入、HQ_AO/XeGTAO 标记、colortex 格式、菜单项与文案、
  `superresolution.v3.json` 的 `schema_version`。

## v1.1 — 2026-12-13

支持 Complementary Reimagined r5.10.1 + Euphoria Patches 1.11.7；产物更名为
`CR_r5.10.1+EP_1.11.7_Spatch`（jar 为 `CR_r5.10.1+EP_1.11.7_Spatch_v1.1.jar`）。

### 算法与兼容性

- 内核同步到 5.10.1 移植版：新增 SR 兼容层（无 SR 时恒等 `srRenderScale` /
  `SRExpandCoord` / `SRClampCoord`；有 SR 时用 `SRClampCoord` 采样深度、`SRExpandCoord`
  做 DH/Voxy 重投影）。
- Distant Horizons / Voxy 的 LOD 深度与重投影并入同一内核；手部与 <11 cm 按 far 处理。
- `composite3` 注入点、dispatch、设置项、菜单与语言片段沿用 v1.0 结构。

### 补丁机制

- 源包指纹更新为 r5.10.1 + EP1.11.7 的 5 个文件 SHA-1；Sundial Lite 仍校验 1.2.0。
- 输出默认名、预设名、备份名（`DOF_BACKUP_pre_spatch_20261213.zip`）同步更新。

## v1.0 — 2026-10-22

首个版本：把 Sundial 物理景深注入 Complementary Reimagined r5.9.3 + Euphoria Patches 1.10.5。

### 功能

- 新增 `DOF_TECHNIQUE`（0 = Legacy / 1 = Sundial 物理，默认 1），Legacy 景深完整保留。
- 算法：物理薄透镜 CoC + CoC spread + scatter-as-gather，合并进 `composite3` 单 pass。
- 新参数：`DOF_SAMPLES`、`DOF_COC_SPREAD_SAMPLES`、`DOF_APERTURE_DIAMETER_SCALE`、
  `DOF_FOCAL_LENGTH`、`DOF_MAX_BLUR_RADIUS`。
- 兼容 EP 原有功能：形状、旋转、色差、变形、蹲伏/望远长焦、焦平面高亮、移轴
  （窗口深度偏移精确换算焦距）、`WB_DOF_I`、`WB_DOF_FOCUS` 三种模式。
- LOD：Distant Horizons / Voxy 深度回退；手部与 <11 cm 按 far 处理。
- UI：`景深算法` 下拉与 `Sundial 物理设置` 子页同排；中英文案与子页翻译。

### 补丁机制

- 自定义 jar，同目录读取原包（文件夹或 zip）与官方 Sundial Lite 1.2.0。
- 注入前校验：Sundial 大小 / SHA-1 / SHA-512（Modrinth 官方值）+ 源包 5 文件 SHA-1。
- 锚点注入 + 重复注入检测；输出整包副本 + 备份 zip + 文档 + GPL 全文 + 预设副本。
