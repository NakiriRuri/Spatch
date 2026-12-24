# shaders/lang/zh_CN.lang
@ 55125 55125 1
screen.EP_VERSION=Euphoria Patches §d1.11.8
@ 118423 118423 39
option.DOF_TECHNIQUE=§e景深算法§r
option.DOF_TECHNIQUE.comment=选择景深所使用的算法。原版: Complementary/Euphoria Patches 原本的模糊。Sundial 物理: 基于物理薄透镜的弥散圆, 附带弥散圆扩散与散射式聚集采样（移植自 Sundial Lite 1.2.0, GPL-3.0）。§c[-]§r 仅影响“视界模糊”中的“景深”。
option.DOF_SAMPLES=Sundial 物理 - 采样数
option.DOF_SAMPLES.comment=Sundial 物理景深的聚集采样数。圆形虚化 20-30 足够, 多边形虚化建议 50-100。§c[-]§r 值越高, 性能开销越大。
option.DOF_COC_SPREAD_SAMPLES=Sundial 物理 - 弥散圆扩散采样数
option.DOF_COC_SPREAD_SAMPLES.comment=用于把前景物体的模糊扩散到背景的深度采样数, 可以消除清晰前景边缘周围的漏光。默认为 10。
option.DOF_APERTURE_DIAMETER_SCALE=Sundial 物理 - 光圈直径缩放
option.DOF_APERTURE_DIAMETER_SCALE.comment=虚拟镜头的光圈。与“景深强度”共同决定模糊的强弱。默认为 0.26。
option.DOF_FOCAL_LENGTH=Sundial 物理 - 镜头焦距
option.DOF_FOCAL_LENGTH.comment=虚拟镜头的焦距, 单位为米。数值越小, 焦点之后的所有物体的模糊越强。
option.DOF_MAX_BLUR_RADIUS=Sundial 物理 - 最大模糊半径
option.DOF_MAX_BLUR_RADIUS.comment=模糊半径的硬上限, 单位为 1080p 下的 15 像素。默认为 1.0。
value.DOF_TECHNIQUE.0=§a原版
value.DOF_TECHNIQUE.1=§cSundial 物理
screen.DOF_SUNDIAL_SETTINGS=Sundial 物理设置

option.HQ_AO=GTAO 截图模式
option.HQ_AO.comment=玩家静止且隐藏 GUI 时，用最高质量的地平线采样（16 切片 × 10 步、6m 半径、192 帧收敛）替代普通 SSAO，仅供截图；OFF 不影响正常游戏。
value.HQ_AO.0=OFF
value.HQ_AO.1=截图（最高质量）
screen.XEGTAO_SETTINGS=实时 GTAO 设置
screen.XEGTAO_SETTINGS.comment=实时环境光遮蔽的半径、强度与采样数；总开关留在 Camera 页。
option.XEGTAO=实时 GTAO
option.XEGTAO.comment=用屏幕空间地平线采样（XeGTAO 风格）计算环境光遮蔽，档位与原版 SSAO 质量一致：关 = 原版 SSAO；档位越高采样越多、边缘与细接触更干净、开销也更大。
value.XEGTAO.0=§a关
value.XEGTAO.1=§c高（4×3）
value.XEGTAO.2=§4极高（6×4）
value.XEGTAO.3=§b极致（8×6）
option.XEGTAO_RADIUS=GTAO 半径
option.XEGTAO_RADIUS.comment=AO 搜索的世界空间半径（米）。越大越能捕捉更远处的遮挡。
option.XEGTAO_STRENGTH=GTAO 强度
option.XEGTAO_STRENGTH.comment=对计算出的 AO 项施加的强度倍率。
option.XEGTAO_DEBUG=GTAO 调试视图
option.XEGTAO_DEBUG.comment=纯白对照视图：把世界渲染成纯白，分别显示原版 SSAO / 实时 GTAO / 无 AO / 截图 GTAO 结果，便于对比。截图 GTAO 需静止并隐藏 GUI（如 F1）才会累积显示。关闭时不影响游玩与性能。
value.XEGTAO_DEBUG.0=§a关
value.XEGTAO_DEBUG.1=§e纯白 + 原版 SSAO
value.XEGTAO_DEBUG.2=§e纯白 + 实时 GTAO
value.XEGTAO_DEBUG.3=§e纯白 + 无 AO
value.XEGTAO_DEBUG.4=§e纯白 + 截图 GTAO
