# shaders/lang/en_US.lang
@ 14136 14136 3
screen.WSR_SETTINGS=World-Space Reflections
screen.WSR_SETTINGS.comment=Settings for world-space reflections. Requires Advanced Color Tracing.

@ 24132 24132 10
option.WORLD_SPACE_PLAYER_EQUIPMENT=WS Player Equipment
option.WORLD_SPACE_PLAYER_EQUIPMENT.comment=Displays armor and items in WSR.
value.WORLD_SPACE_PLAYER_EQUIPMENT.-1=OFF
value.WORLD_SPACE_PLAYER_EQUIPMENT.1=ON

option.WORLD_SPACE_SKY_OBJECTS=WS Sun and Moon
option.WORLD_SPACE_SKY_OBJECTS.comment=Shows the sun and moon in WSR.
value.WORLD_SPACE_SKY_OBJECTS.-1=OFF
value.WORLD_SPACE_SKY_OBJECTS.1=ON

@ 178541 178541 74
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

option.WORLD_SPACE_SHAPES=WSR Non-Full Blocks
option.WORLD_SPACE_SHAPES.comment=Reflects supported non-full blocks.
value.WORLD_SPACE_SHAPES.-1=OFF
value.WORLD_SPACE_SHAPES.1=ON
option.WSR_VOLUME_HEIGHT=WSR Height
option.WSR_VOLUME_HEIGHT.comment=The distance vertically you can see world-space reflections.
value.WSR_VOLUME_HEIGHT.64=64 Blocks
value.WSR_VOLUME_HEIGHT.128=128 Blocks
value.WSR_VOLUME_HEIGHT.256=256 Blocks

option.WSR_REBUILD_PERCENT=WSR Rebuild per Frame
option.WSR_REBUILD_PERCENT.comment=Amount of time for a full refresh of WSR block data to happen.
value.WSR_REBUILD_PERCENT.5.0=5% (20 frames)
value.WSR_REBUILD_PERCENT.10.0=10% (10 frames)
value.WSR_REBUILD_PERCENT.12.5=12.5% (8 frames)
value.WSR_REBUILD_PERCENT.25.0=25% (4 frames)
value.WSR_REBUILD_PERCENT.50.0=50% (2 frames)
value.WSR_REBUILD_PERCENT.100.0=100% (every frame)

option.WORLD_SPACE_LIGHTING_ATLAS=WSR Lighting Atlas
option.WORLD_SPACE_LIGHTING_ATLAS.comment=Reuses diffuse lighting between WSR rebuilds on native block faces.
value.WORLD_SPACE_LIGHTING_ATLAS.-1=OFF
value.WORLD_SPACE_LIGHTING_ATLAS.1=ON
option.WSR_LIGHTING_RES=WSR Lighting Tile Resolution
option.WSR_LIGHTING_RES.comment=Lighting samples per block face.
value.WSR_LIGHTING_RES.8=8x8
value.WSR_LIGHTING_RES.16=16x16

option.WORLD_SPACE_SMOOTH_LIGHTING=WSR Smooth Lighting
option.WORLD_SPACE_SMOOTH_LIGHTING.comment=Smooths lighting and ambient occlusion in WSR block faces.
value.WORLD_SPACE_SMOOTH_LIGHTING.-1=OFF
value.WORLD_SPACE_SMOOTH_LIGHTING.1=ON
