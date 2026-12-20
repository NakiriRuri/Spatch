# shaders/lib/misc/pixelation.glsl
@ 471 494 8
#if defined COMPUTE_SHADER
    vec2 ComputeTexelOffset(vec2 uv, vec4 texelSize) { return vec2(0.0); }
    vec2 ComputeTexelOffset(sampler2D tex, vec2 uv) { return vec2(0.0); }
    vec4 TexelSnap(vec4 value, vec2 texelOffset) { return value; }
    vec3 TexelSnap(vec3 value, vec2 texelOffset) { return value; }
    vec2 TexelSnap(vec2 value, vec2 texelOffset) { return value; }
    float TexelSnap(float value, vec2 texelOffset) { return value; }
#elif defined FRAGMENT_SHADER
