# shaders/lib/materials/materialMethods/reflections.glsl
@ 39 39 1
#include "/lib/materials/materialMethods/reflectionValidation.glsl"
@ 1354 1354 107
float GetWSRSurfaceBias(vec3 viewPos) {
    return 0.001 + 3.576278687e-7 * abs(gbufferProjectionInverse[2][3]) * dot(viewPos, viewPos);
}

vec3 GetWSRReflectionStart(vec3 viewPos, vec3 normal, vec3 rayDir, float surfaceBias) {
    return viewPos + rayDir * (surfaceBias / max(dot(rayDir, normal), 0.04));
}

vec3 GetSSRReflectionStart(vec3 viewPos, vec3 normal, vec3 rayDir, float distance, float fresnel) {
    float clearance = distance * 0.025 * (1.0 - fresnel) + 0.05;
    return viewPos + rayDir * (clearance / max(dot(rayDir, normalize(normal)), 0.04));
}

#if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
    float GetSSREdgeFade(vec2 edgeDistance) {
        vec2 fade = 1.0 - smoothstep(0.8, 1.0, edgeDistance);
        return fade.x * fade.y;
    }
#endif

#if (defined COMPOSITE || WATER_REFLECT_QUALITY >= 2) && (WORLD_SPACE_REFLECTIONS_INTERNAL == -1 || WORLD_SPACE_REF_MODE == 2) && !defined WSR_TRACE_PREPASS
    vec3 GetSSRDepthPos(vec2 rayCoord, vec2 sampleCoord, sampler2D depthtex, out float sampleDepth, out bool lodHit) {
        sampleDepth = texture2D(depthtex, sampleCoord).r;
        vec3 depthPos = ScreenToView(vec3(rayCoord, sampleDepth));
        lodHit = false;

        #if defined GBUFFERS_WATER && (defined DISTANT_HORIZONS || defined VOXY)
            if (sampleDepth >= 1.0) {
                #ifdef VOXY
                    sampleDepth = texture2D(vxDepthTexOpaque, sampleCoord).r;
                    if (sampleDepth < 1.0) {
                        depthPos = ScreenToViewVoxy(vec3(rayCoord, sampleDepth));
                        lodHit = true;
                    }
                #endif
                #ifdef DISTANT_HORIZONS
                    sampleDepth = texture2D(dhDepthTex1, sampleCoord).r;
                    if (sampleDepth < 1.0) {
                        depthPos = nvec3(dhProjectionInverse * vec4(vec3(rayCoord, sampleDepth) * 2.0 - 1.0, 1.0));
                        lodHit = true;
                    }
                #endif
            }
        #endif

        return depthPos;
    }

    bool SampleSSRDepth(vec3 viewPos, sampler2D depthtex, vec2 rEdge,
                        out vec3 refPos, out vec3 depthPos, out bool lodHit) {
        refPos = vec3(0.0, 0.0, 1.0);
        depthPos = vec3(0.0);
        lodHit = false;
        vec4 clipPos = gbufferProjection * vec4(viewPos, 1.0);
        if (clipPos.w <= 0.0) return false;

        vec2 rayCoord = clipPos.xy / clipPos.w * 0.5 + 0.5;
        vec2 sampleCoord = rayCoord;
        #ifdef TAA
            sampleCoord = TAAJitter(sampleCoord, 0.5);
        #endif
        if (abs(sampleCoord.x - 0.5) > rEdge.x || abs(sampleCoord.y - 0.5) > rEdge.y) return false;

        float sampleDepth;
        depthPos = GetSSRDepthPos(rayCoord, sampleCoord, depthtex, sampleDepth, lodHit);
        refPos = vec3(sampleCoord, sampleDepth);
        return true;
    }

    void RefineSSRHit(vec3 start, vec3 rayDir, sampler2D depthtex, vec2 rEdge,
                      inout vec3 refPos, inout vec3 rfragpos, inout bool lodHit, inout float err) {
        vec3 viewDir = normalize(rfragpos);
        vec3 crossRayView = cross(rayDir, viewDir);
        float crossLength2 = dot(crossRayView, crossRayView);
        if (crossLength2 < 1e-6) return;

        float s0 = -dot(cross(start, viewDir), crossRayView) / crossLength2;
        float g0 = dot(rfragpos - (start + rayDir * s0), viewDir);
        float s1 = max(dot(rfragpos - start, rayDir), 0.0);

        for (int i = 0; i < 4; i++) {
            vec3 rayPos = start + rayDir * s1;
            vec3 candidateRefPos, depthPos;
            bool candidateLodHit;
            if (!SampleSSRDepth(rayPos, depthtex, rEdge, candidateRefPos, depthPos, candidateLodHit)
                || candidateRefPos.z >= 1.0) break;

            float candidateErr = length(depthPos - rayPos);
            if (candidateErr < err) {
                refPos = candidateRefPos;
                rfragpos = depthPos;
                lodHit = candidateLodHit;
                err = candidateErr;
            }

            if (i == 3) break;
            float g1 = dot(depthPos - rayPos, normalize(rayPos));
            float gDif = g1 - g0;
            if (abs(gDif) < 1e-7) break;
            float s2 = s1 - g1 * (s1 - s0) / gDif;
            s0 = s1;
            g0 = g1;
            s1 = max(s2, 0.0);
        }
    }
#endif

@ 1554 1700 2
                   float smoothness, vec3 geoNormal, vec3 color, vec3 shadowMult, float highlightMult,
                   float enderDragonDead, vec2 texelOffset, vec3 normalGradX, vec3 normalGradY) {
@ 1883 1924 1
        vec2 rEdge = vec2(0.5, 0.5);
@ 2609 2670 1
    WSR_PRECISE vec3 nViewPosR = normalize(reflect(nViewPos, normalMR));
@ 3125 3125 6

    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
        vec3 reflectionOriginNormal = normalize(dot(geoNormal, geoNormal) > 1e-6 ? geoNormal : normalMR);
        float reflectionBias = GetWSRSurfaceBias(viewPos);
        WSR_PRECISE vec3 reflectionStart = GetWSRReflectionStart(viewPos, reflectionOriginNormal, nViewPosR, reflectionBias);
    #endif
@ 3331 3687 5
    // In COMPOSITE, translucents skip SSR and return covered WSR terrain before adding sky.
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined COMPOSITE
        bool wsrTranslucent = z0 != z1;
    #else
        const bool wsrTranslucent = false;
@ 3799 3930 7
    // Declared here because the WSR path may leave SSR variables untouched and the end effects below read them.
    vec3 start = vec3(0.0);
    vec3 viewPosRT = vec3(0.0);
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
        float hitConfidence = 1.0;
    #endif
    #if (defined COMPOSITE || WATER_REFLECT_QUALITY >= 1) && (WORLD_SPACE_REFLECTIONS_INTERNAL == -1 || WORLD_SPACE_REF_MODE == 2) && !defined WSR_TRACE_PREPASS
@ 4037 4037 1
            if (!wsrTranslucent) {
@ 4065 4156 0
@ 4239 4357 1
                vec3 rayDir = normalize(reflect(nViewPos, normalMR)); // Not using nViewPosR because normalMR changed
@ 4375 4416 1
                vec3 rayDir = nViewPosR;
@ 4435 4582 0
@ 4583 4834 2
            start = GetSSRReflectionStart(viewPos, normalMR, rayDir, lViewPos, fresnel);
            float startLength = length(start - viewPos);
@ 4835 4859 0
@ 4963 5229 1
            bool lodHit = false;
@ 5230 6259 18
            bool startHidden = SampleSSRDepth(start, depthtex, rEdge, refPos, rfragpos, lodHit)
                               && refPos.z < 1.0 && dot(rfragpos, rfragpos) < dot(start, start);
            if (startHidden) {
                float visibleLength = 0.0;
                float hiddenLength = startLength;
                for (int i = 0; i < 5; i++) {
                    float midLength = 0.5 * (visibleLength + hiddenLength);
                    vec3 rayPos = viewPos + rayDir * midLength;
                    vec3 midRefPos, midDepthPos;
                    bool midLodHit;
                    if (SampleSSRDepth(rayPos, depthtex, rEdge, midRefPos, midDepthPos, midLodHit)
                        && midRefPos.z < 1.0 && dot(midDepthPos, midDepthPos) < dot(rayPos, rayPos)) {
                        hiddenLength = midLength;
                        refPos = midRefPos;
                        rfragpos = midDepthPos;
                        lodHit = midLodHit;
                    } else {
                        visibleLength = midLength;
@ 6281 6281 16
                }
                err = length(viewPos + rayDir * hiddenLength - rfragpos);
                startHidden = err < startLength;
            }

            if (!startHidden) {
                vec3 vector = rayDir * 0.5;
                viewPosRT = start + vector;
                vec3 tvector = vector;

                #if WORLD_SPACE_REFLECTIONS_INTERNAL == -1
                    int sampleCount = 30;
                    int refinementCount = 6;
                #else
                    int sampleCount = 38;
                    int refinementCount = 10;
@ 6305 6354 3
                int sr = 0;
                for (int i = 0; i < sampleCount; i++) {
                    if (!SampleSSRDepth(viewPosRT, depthtex, rEdge, refPos, rfragpos, lodHit)) break;
@ 6355 6615 14
                    err = length(viewPosRT - rfragpos);
                    if (err * 0.33333 < length(vector)) {
                        sr++;
                        if (sr >= refinementCount) break;
                        tvector -= vector;
                        vector *= 0.1;
                    }
                    vector *= 2.0;
                    tvector += vector * (0.95 + 0.1 * dither);
                    viewPosRT = start + tvector;
                }

                if (sr > 0 && refPos.z < 1.0) {
                    RefineSSRHit(start, rayDir, depthtex, rEdge, refPos, rfragpos, lodHit, err);
@ 6633 6768 0
@ 6782 6782 1
            dist = length(rfragpos - viewPos);
@ 6832 6868 10

            #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
                #if !defined COMPOSITE || BLOCK_REFLECT_QUALITY >= 2
                    if (!lodHit && lViewPosRT <= 0.25 * COLORED_LIGHTING_INTERNAL) {
                        float pixelSize = 2.0 * lViewPosRT / (gbufferProjection[1][1] * viewHeight);
                        float depthTolerance = 0.005 + pixelSize;
                        hitConfidence = 1.0 - smoothstep(depthTolerance, 2.0 * depthTolerance, err);
                    }
                #endif
            #endif
@ 6964 7338 1
                bool possibleReflection = startHidden || dot(normalize(rfragpos - start), geoNormal) > 0.0;
@ 7660 7793 1
                    vec4 viewPosPrev = vec4(rfragpos, 1.0);
@ 8199 8199 3
                    #ifdef TAA
                        refPos.xy = TAAJitter(refPos.xy, 0.5, (int(framemod8) + 7) % 8);
                    #endif
@ 8340 8340 3
                #if !defined DH_WATER && !defined VOXY_PATCH
                    && (lodHit || refPos.z > 0.56)
                #endif
@ 8786 8874 5
                #if WORLD_SPACE_REFLECTIONS_INTERNAL == -1
                    float border = clamp(1.0 - pow(max(cdist.x, cdist.y), 50.0), 0.0, 1.0);
                #else
                    float border = GetSSREdgeFade(cdist);
                #endif
@ 8958 9021 0
@ 9084 9084 1
                        vec2 edgeFactor = pow2(pow2(pow2(cdist)));
@ 9337 9422 1
                            reflection.rgb = texture2D(colortex9, refPos.xy).rgb;
@ 9452 9542 4
                            reflection.rgb = texture2D(colortex19, refPos.xy).rgb;
                        #endif
                        #if WORLD_SPACE_REFLECTIONS_INTERNAL == -1
                            reflection.a = 1.0;
@ 9573 9642 0
@ 10305 10460 1
                        reflection.rgb = texture2DLod(colortex9, refPos.xy, lod).rgb;
@ 10518 10519 0
@ 11021 11392 5
                    #if WORLD_SPACE_REFLECTIONS_INTERNAL == -1
                        edgeFactor.x = pow2(edgeFactor.x);
                        edgeFactor = 1.0 - edgeFactor;
                        float refFactor = pow(edgeFactor.x * edgeFactor.y, 2.0 + 3.0 * GetLuminance(reflection.rgb));
                        reflection.a *= refFactor;
@ 11419 11466 0
@ 11521 11575 2
                float rayNearestLength = length(viewPos + rayDir * max(-dot(viewPos, rayDir), 0.0));
                float posDif = lViewPosRT - rayNearestLength;
@ 11652 11652 1
            }
@ 12149 12149 3
            #ifdef TAA
                screenPosR.xy = TAAJitter(screenPosR.xy, 0.5);
            #endif
@ 12277 12447 4
                #if WORLD_SPACE_REFLECTIONS_INTERNAL == -1
                    vec2 edgeFactor = pow2(pow2(pow2(screenPosRM / rEdge)));
                    screenPosR.y += (dither - 0.5) * (0.03 * (edgeFactor.x + edgeFactor.y) + 0.001);
                #endif
@ 12550 12608 5
                vec3 rayScreenPos = screenPosR;
                #ifdef TAA
                    rayScreenPos.xy = TAAJitter(rayScreenPos.xy, -0.5);
                #endif
                vec3 viewPosR = ScreenToView(rayScreenPos);
@ 12775 12848 1
                    vec4 screenPos1DH = vec4(rayScreenPos.xy, z1RDH, 1.0);
@ 13191 13330 1
                    reflection.rgb = texture2D(colortex9, screenPosR.xy).rgb;
@ 13331 13452 6
                    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
                        reflection.a = GetSSREdgeFade(screenPosRM / rEdge);
                    #else
                        edgeFactor = 1.0 - edgeFactor;
                        reflection.a = edgeFactor.x * pow2(edgeFactor.y);
                    #endif
@ 14186 14186 7
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
        reflection.a *= hitConfidence;
        #ifdef COMPOSITE
            reflection.rgb *= reflection.a;
        #endif
    #endif
    if (reflection.a <= 0.0) refDist = far;
@ 14291 14291 25
        #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined COMPOSITE && (BLOCK_REFLECT_QUALITY >= 2 || WATER_REFLECT_QUALITY >= 1)
            #if BLOCK_REFLECT_QUALITY < 2 && WATER_REFLECT_QUALITY < 2
                if (wsrTranslucent)
            #endif
            {
                float traceLength = far;
                vec4 wsrReflection = GetWSR(ViewToPlayer(reflectionStart), nViewPos, normalMR, nViewPosR, normalGradX, normalGradY,
                                            RVdotU, RVdotS, z0, dither, traceLength, wsrTranslucent,
                                            length(reflectionStart - viewPos));
                float wsrWeight = (1.0 - reflection.a) * wsrReflection.a;
                if (wsrWeight > reflection.a) refDist = traceLength;
                reflection.rgb += wsrReflection.rgb * wsrWeight;
                reflection.a += wsrWeight;
            }
        #endif

        #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined COMPOSITE
            // Translucents replace only covered background.
            if (wsrTranslucent) return SanitizeReflection(reflection);
        #endif

        #ifdef WSR_TRACE_PREPASS
            return vec4(0.0);
        #endif

@ 16056 16079 1
    return SanitizeReflection(reflection);
