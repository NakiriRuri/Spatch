# shaders/lib/materials/materialMethods/reflectionBlurFilter.glsl
@ 0 0 2
#include "/lib/materials/materialMethods/reflectionValidation.glsl"

@ 1292 1292 1
            if (!IsFiniteReflection(sampleCol)) continue;
@ 2033 2061 2
    if (weightSum <= 0.0) return SanitizeReflection(centerCol);
    return SanitizeReflection(sum / weightSum);
