# shaders/lang/en_US.lang
@ 178541 178541 41
# Non-SR features ported from Comp5.10d6EuphoriaPatches_1.11.0-dev9.
screen.DOF_SUNDIAL_SETTINGS=Sundial Physical Settings

option.HQ_AO=GTAO Screenshot Mode
option.HQ_AO.comment=When the player stands still with the GUI hidden, replaces the regular SSAO with the highest-quality horizon sampling (16 slices x 10 steps, 6 m radius, 192-frame converge). Intended for screenshots; OFF leaves gameplay untouched.
value.HQ_AO.0=OFF
value.HQ_AO.1=Screenshot (Max)
screen.XEGTAO_SETTINGS=Real-time GTAO Settings
screen.XEGTAO_SETTINGS.comment=Radius, strength and sample count for real-time ambient occlusion. The master switch stays on the Camera page.
option.XEGTAO=Real-time GTAO
option.XEGTAO.comment=XeGTAO-style screen-space horizon-based ambient occlusion, mirroring the stock SSAO quality tiers. OFF keeps the original SSAO; higher tiers cost more but clean up edges and thin contacts.
value.XEGTAO.0=§aOFF
value.XEGTAO.1=§cHigh (4x3)
value.XEGTAO.2=§4Very High (6x4)
value.XEGTAO.3=§bExtreme (8x6)

option.DOF_TECHNIQUE=§eDOF Algorithm§r
option.DOF_TECHNIQUE.comment=Selects the algorithm used by Depth of Field. Legacy: the original Complementary/Euphoria Patches blur. Sundial Physical: physical thin-lens circle of confusion with CoC spread and scatter-as-gather sampling, ported from Sundial Lite 1.2.0 (GPL-3.0). §c[-]§r Only affects "Depth of Field" in World Blur.
option.DOF_SAMPLES=Sundial Physical - Samples
option.DOF_SAMPLES.comment=Gather samples used by the Sundial Physical DOF. 20-30 is enough for round shapes, 50-100 for polygons. §c[-]§r Performance decreases with higher values.
option.DOF_COC_SPREAD_SAMPLES=Sundial Physical - CoC Spread Samples
option.DOF_COC_SPREAD_SAMPLES.comment=Depth samples used to spread the blur of foreground objects over the background, which removes the light bleeding around sharp foreground edges. Default is 10.
option.DOF_APERTURE_DIAMETER_SCALE=Sundial Physical - Aperture Diameter Scale
option.DOF_APERTURE_DIAMETER_SCALE.comment=Aperture of the virtual lens. Together with "Depth of Field Strength" it sets how strong the blur is. Default is 0.26.
option.DOF_FOCAL_LENGTH=Sundial Physical - Camera Focal Length
option.DOF_FOCAL_LENGTH.comment=Focal length of the virtual lens in metres. Smaller values increase the blur of everything behind the focus point.
option.DOF_MAX_BLUR_RADIUS=Sundial Physical - Max Blur Radius
option.DOF_MAX_BLUR_RADIUS.comment=Hard limit of the blur radius, in units of 15 pixels at 1080p. Default is 1.0.
value.DOF_TECHNIQUE.0=§aLegacy
value.DOF_TECHNIQUE.1=§cSundial Physical
option.XEGTAO_RADIUS=GTAO Radius
option.XEGTAO_RADIUS.comment=World-space radius of the AO search, in meters. Larger values pick up occlusion from farther surfaces.
option.XEGTAO_STRENGTH=GTAO Strength
option.XEGTAO_STRENGTH.comment=Intensity multiplier applied to the computed AO term.
option.XEGTAO_DEBUG=GTAO Debug View
option.XEGTAO_DEBUG.comment=White comparison view: renders a pure white world and shows stock SSAO, real-time GTAO, no AO, or the screenshot GTAO term (stand still with the GUI hidden, e.g. F1). Has no effect on gameplay when off.
value.XEGTAO_DEBUG.0=§aOFF
value.XEGTAO_DEBUG.1=§eWhite + original SSAO
value.XEGTAO_DEBUG.2=§eWhite + real-time GTAO
value.XEGTAO_DEBUG.3=§eWhite without AO
value.XEGTAO_DEBUG.4=§eWhite + screenshot GTAO
