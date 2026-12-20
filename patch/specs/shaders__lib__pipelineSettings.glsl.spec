# shaders/lib/pipelineSettings.glsl
@ 3 60 1
const int colortex0Format = RGBA16F; //main color (SR frame generation: must match superresolution.v3.json internal_format rgba16f)
@ 430 701 1
const int colortex5Format = R8;             //cloud linear depth & volumetric light factor
@ 948 1043 2
const int colortex8Format = RGBA16F;        //background reflection for WSR to replace (rgb) & SSR coverage (a)
const int colortex9Format = R11F_G11F_B10F; //scene image for reflections
@ 1298 1865 0
@ 1934 2013 3
const int colortex19Format = R11F_G11F_B10F; //scene image for voxy reflections
const int colortex16Format = RGBA16F;       //Screenshot AO accumulation (r: AO, g: count, b: depth code)
const int colortex17Format = RG16F;         //motion vectors for Super Resolution (frame generation)
@ 2017 2017 10
#if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
/*
const int colortex4Format = RGBA16_SNORM;   //normalM & reflection strength
*/
#else
/*
const int colortex4Format = RGBA8_SNORM;    //normalM & reflection strength
*/
#endif

@ 2294 2294 5
#if SR_ENABLE
const bool colortex17Clear = true;
#endif
const bool colortex16Clear = false;
const bool colortex9Clear = false;
@ 2401 2537 0
@ 2573 2580 0
