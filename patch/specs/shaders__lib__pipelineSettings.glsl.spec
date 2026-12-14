# shaders/lib/pipelineSettings.glsl
@ 3 60 1
const int colortex0Format = RGBA16F; //main color (SR frame generation: must match superresolution.v3.json internal_format rgba16f)
@ 2013 2013 2
const int colortex16Format = RGBA16F;       //Screenshot AO accumulation (r: AO, g: count, b: depth code)
const int colortex17Format = RG16F;         //motion vectors for Super Resolution (frame generation)
@ 2294 2294 4
#if SR_ENABLE
const bool colortex17Clear = true;
#endif
const bool colortex16Clear = false;
