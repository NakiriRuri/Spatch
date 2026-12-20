# shaders/lib/lighting/heldLighting.glsl
@ 0 0 4
#if COLORED_LIGHTING_INTERNAL > 0
    #include "/lib/colors/specialBlocklightColors.glsl"
#endif

@ 1045 1211 9
        // This keeps the compiler from unrolling...
        vec4 specialHeldLightCol = vec4(0.0), specialHeldLightCol2 = vec4(0.0);
        int heldLookups = heldItemId2 == heldItemId ? 1 : 2;
        for (int hand = 0; hand < heldLookups; hand++) {
            vec4 handColor = GetSpecialBlocklightColor((hand == 0 ? heldItemId : heldItemId2) - 44000);
            if (hand == 0) specialHeldLightCol = handColor;
            else specialHeldLightCol2 = handColor;
        }
        if (heldLookups == 1) specialHeldLightCol2 = specialHeldLightCol;
@ 5153 5153 6

vec3 GetHeldLightingGated(vec3 playerPos, vec3 color, float emission, vec3 worldGeoNormal, vec3 normalM, vec3 viewPos) {
    if (heldBlockLightValue > 0 || heldBlockLightValue2 > 0 || (heldItemId >= 44000 && heldItemId < 45000) || (heldItemId2 >= 44000 && heldItemId2 < 45000))
        return GetHeldLighting(playerPos, color, emission, worldGeoNormal, normalM, viewPos);
    return vec3(0.0);
}
