# shaders/lib/lighting/mainLighting.glsl
@ 2169 2169 14
#if defined GBUFFERS_TERRAIN || defined WSR_HIT_LIGHTING
    #define LIGHTING_TERRAIN_PATH
#endif
#if defined DO_PIXELATION_EFFECTS && !defined WSR_HIT_LIGHTING
    #define LIGHTING_PIXELATION
#endif
#if defined WSR_HIT_LIGHTING && defined WSR_ATLAS_BAKE
    #define LIGHTING_ATLAS_BAKE
#endif

#ifdef LIGHTING_PIXELATION
    #include "/lib/misc/pixelation.glsl"
#endif

@ 4038 4038 30
#ifdef OVERWORLD
// Sky light dims block light, mostly in daylight.
float GetBlockLightSkyFade(float lightmapX, float lightmapY2, float shadowMultFloat, float emission) {
    float lxFactor = (sunVisibility2 * 0.4 + (0.6 - 0.6 * invNoonFactor2)) * (6.0 - 5.0 * rainFactor);
    lxFactor *= lightmapY2 + lightmapY2 * 2.0 * pow2(shadowMultFloat);
    lxFactor = max0(lxFactor - emission * 1000000.0);
    return pow(lightmapX / 60.0 + 0.001, 0.09 * lxFactor);
}
#endif

#ifdef LIGHT_HIGHLIGHT
vec3 GetLightHighlight(vec3 shadowMult, float highlightAmount) {
    vec3 lightHighlight = isEyeInWater != 1 ? shadowMult : pow(shadowMult, vec3(0.25)) * 0.35;
    lightHighlight *= highlightAmount * highlightColor;

    #ifdef LIGHT_COLOR_MULTS
        lightHighlight *= lightColorMult;
    #endif
    #ifdef MOON_PHASE_INF_REFLECTION
        lightHighlight *= pow2(moonPhaseInfluence);
    #endif
    return lightHighlight;
}
#endif

vec3 GetFinalDiffuse(float shade, vec3 light, float emission) {
    // sqrt() for a bit more realistic light mix, max() to prevent NaNs
    return sqrt(max(shade * light + pow2(emission), vec3(0.0)));
}

@ 4051 4051 16
#ifdef WSR_HIT_LIGHTING
void DoWorldSpaceLighting(inout vec4 color, inout vec3 shadowMult, vec3 playerPos, vec3 viewPos, float lViewPos, vec3 geoNormal, vec3 normalM, float dither,
                vec3 worldGeoNormal, vec2 lightmap, bool noSmoothLighting, bool noDirectionalShading, bool noVanillaAO,
                bool centerShadowBias, int subsurfaceMode, float smoothnessG, float highlightMult, float emission,
                vec4 glColor, vec2 signMidCoordPos) {
    vec3 normal = geoNormal;
    float NdotU = dot(normal, upVec);
    float geoNdotU = NdotU;
    float NdotUmax0 = max0(NdotU);
    // dev3 lighting body also runs on the WSR hit-lighting path; provide the
    // dev3-only extension state with neutral defaults.
    float purkinjeOverwrite = 0.0;
    bool isLightSource = false;
    float enderDragonDead = 1.0;
    vec3 metalHighlightTint = vec3(1.0);
#else
@ 4556 4556 1
#endif
@ 4786 4819 1
    #ifdef LIGHTING_PIXELATION
@ 9291 9385 1
        enderDragonDead = 1.0 - texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
@ 11559 11600 0
@ 12647 12774 1
        #if SHADOW_QUALITY == -1 && (defined LIGHTING_TERRAIN_PATH || defined DH_TERRAIN || defined DH_WATER || defined VOXY_PATCH)
@ 13481 13517 1
            #ifdef LIGHTING_TERRAIN_PATH
@ 15508 15595 1
                        #if defined LIGHTING_PIXELATION && defined PIXELATED_SHADOWS
@ 15789 15837 1
                        #ifdef LIGHTING_TERRAIN_PATH
@ 16226 16350 1
                                #if defined PERPENDICULAR_TWEAKS && SHADOW_QUALITY >= 2 && !defined DIMENSION_SPACE_AIRLESS && !defined WSR_HIT_LIGHTING
@ 18174 18226 1
                            #ifdef LIGHTING_TERRAIN_PATH
@ 18857 18913 1
                                #ifdef LIGHTING_TERRAIN_PATH
@ 19714 19762 1
                        #ifdef LIGHTING_TERRAIN_PATH
@ 22444 22492 1
                        #ifdef LIGHTING_TERRAIN_PATH
@ 25582 25748 2
                #if defined LIGHTING_PIXELATION && defined PIXELATED_SHADOWS
                    shadowMult *= GetCloudShadow(playerPosPixelated, worldGeoNormal);
@ 28227 28227 4
    #ifdef LIGHTING_ATLAS_BAKE
        wsrAtlasShadow = shadowMult;
    #endif

@ 33512 33512 7
        #ifdef LIGHTING_ATLAS_BAKE
            vec3 detail = max(specialLighting, vec3(0.0));
            detail *= 0.22 / (0.2 + 0.8 * GetLuminance(detail));
            wsrAtlasBlockLight = vec4(specialLighting * 0.9, lightmapXM);
            wsrAtlasLightDetail = pow2(detail);
        #endif

@ 33773 33773 4
            #ifdef LIGHTING_ATLAS_BAKE
                wsrAtlasBlockLight.rgb = mix(blockLighting, wsrAtlasBlockLight.rgb, COLORED_LIGHT_SATURATION * 0.01);
                wsrAtlasLightDetail *= COLORED_LIGHT_SATURATION * 0.01;
            #endif
@ 34414 34414 4
        #ifdef LIGHTING_ATLAS_BAKE
            wsrAtlasBlockLight.rgb = mix(wsrAtlasBlockLight.rgb, blockLighting, blocklightDecider);
            wsrAtlasLightDetail *= 1.0 - blocklightDecider;
        #endif
@ 35171 35247 1
        #if !defined LIGHTING_PIXELATION || !defined PIXELATED_BLOCKLIGHT
@ 35772 35902 1
            vec3 heldLighting = GetHeldLightingGated(playerPosForHeldLighting, color.rgb, emission, worldGeoNormal, normalM, viewPos);
@ 37817 38147 1
            blockLighting *= GetBlockLightSkyFade(lightmapXM, lightmapY2, shadowMultFloat, emission);
@ 43127 43198 1
        #if defined LIGHTING_PIXELATION && defined PIXELATED_SHADOWS
@ 43748 43814 1
        #if defined LIGHTING_PIXELATION && defined PIXELATED_AO
@ 44023 44059 1
            #ifdef LIGHTING_TERRAIN_PATH
@ 45727 45885 1
                float specularHighlight = GGX(normalM, nViewPos, lightVec, NdotLmax0Spec, smoothnessG, highlightF0, normalM) * NdotLmax0Spec / max(NdotLmax0, 0.0001);
@ 45903 46016 1
                float specularHighlight = GGX(normalM, nViewPos, lightVec, NdotLmax0, smoothnessG, highlightF0, normalM);
@ 46739 46869 4
    #ifdef LIGHTING_ATLAS_BAKE
        wsrAtlasSceneLight = vec4(pow2(sceneLighting) + minLighting, pow2(directionShade * vanillaAO));
    #endif
    vec3 finalDiffuse = pow2(directionShade * vanillaAO) * (blockLighting + pow2(sceneLighting) + minLighting) + pow2(emission);
@ 47305 47305 4

#undef LIGHTING_TERRAIN_PATH
#undef LIGHTING_PIXELATION
#undef LIGHTING_ATLAS_BAKE
