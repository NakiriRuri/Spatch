# shaders/lib/lighting/ggx.glsl
@ 127 127 3
    NoL = clamp(NoL, 0.0, 1.0);
    NoV = clamp(NoV, 0.0, 1.0);
    VoL = clamp(VoL, -1.0, 1.0);
@ 277 349 1
    float rOverLengthT = radiusCos * radiusTan / sqrt(max(1.0 - RoL * RoL, 1e-8));
@ 1045 1109 2
    float rotationLength2 = xDenom * xDenom + xNum * xNum;
    float twoX1 = rotationLength2 > 1e-20 ? 2.0 * xNum / rotationLength2 : 0.0;
@ 1432 1477 1
    return clamp(NoH * NoH / max(HoH, 1e-8), 0.0, 1.0);
@ 1480 1581 3
float GGX(vec3 normalM, vec3 viewPos, vec3 lightVec, float NdotLmax0, float smoothnessG, float f0, vec3 geoNormal) {
    float dotNV = dot(normalM, -viewPos);
    if (NdotLmax0 <= 0.0 || dot(geoNormal, lightVec) <= 0.0) return 0.0;
@ 1723 1773 4
    vec3 halfVec = lightVec - viewPos;
    float halfLength2 = dot(halfVec, halfVec);
    if (halfLength2 <= 1e-12) return 0.0;
    halfVec *= inversesqrt(halfLength2);
@ 1774 1875 1
    float dotLH = clamp(dot(halfVec, lightVec), 1e-6, 1.0);
@ 2311 2382 1
    float NdotLmax0M = sqrt3(NdotLmax0 * max0(dot(geoNormal, lightVec)));
