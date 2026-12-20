# shaders/program/deferred1.glsl
@ 553 553 12



#if HQ_AO
// Screenshot AO helper: fragment-only, uses texCoord/texelCoord.
#include "/lib/lighting/hqAo.glsl"
#endif

#if (XEGTAO > 0 || XEGTAO_DEBUG == 2) && SSAO_QUALI > 0
#include "/lib/lighting/xegtao.glsl"
#endif

@ 14969 14969 1
    bool unjittered = false;
@ 15143 15143 10
    // Screenshot AO result, only declared when enabled.
    #if HQ_AO
        vec4 hqAoResult = vec4(1.0, 0.0, 1.0, 1.0);
    #endif

    #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
        float xeDebugAo = 1.0;
        float xeWhiteAo = 1.0;
    #endif

@ 16394 16394 4
        float xeBaseSsao = ssao; // captured before HQ AO so mode 2 compares the stock SSAO
        #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
            xeWhiteAo = xeBaseSsao; // stock SSAO kept for the white comparison view
        #endif
@ 16395 16395 26
        // Screenshot AO: computed only while standing still with the GUI hidden.
        // Its result is applied once after the real-time AO below.
        #if HQ_AO
            if (hideGUI == 1 && !isViewMoving() && z0 > 0.56 && z0 < 0.9999) {
                hqAoResult = HQ_AO_Accumulate(viewPos.xyz, lViewPos, z0, dither);
            }
        #endif

        // Real-time GTAO, computed from depthtex1 by lib/lighting/xegtao.glsl.
        #if (XEGTAO > 0 || XEGTAO_DEBUG == 2) && SSAO_QUALI > 0
            if (z0 > 0.56 && z0 < 0.9999) {
                float xeAoFinal = XeGTAO_Compute(z0);
                #if XEGTAO_DEBUG == 2
                    xeDebugAo = xeAoFinal;
                #endif
                #if XEGTAO > 0
                    ssao = xeAoFinal;
                #endif
            }
        #endif
        // Screenshot AO wins over the real-time AO so the still+GUI-hidden frame uses the highest quality values.
        #if HQ_AO
            if (hideGUI == 1 && !isViewMoving() && z0 > 0.56 && z0 < 0.9999) {
                ssao = pow(clamp01(hqAoResult.x), SSAO_I * 0.004);
            }
        #endif
@ 16685 16840 4
            unjittered = texture4.a < 0.0;
            // Decode the raw (pre-lighting) albedo magnitude stashed by the gbuffer pass in colortex4's alpha.
            // Unjittered surfaces carry the negative marker in colortex4.a instead, so fall back to a neutral 0.8.
            float rawAlbedoF0 = unjittered ? 0.8 : (texture4.a > 0.0 ? clamp(texture4.a, 0.02, 0.99) : 0.8);
@ 26286 26333 0
@ 28141 28164 24
    #if XEGTAO_DEBUG == 1 && SSAO_QUALI > 0
        color.rgb = vec3(xeWhiteAo); // debug: white world + stock SSAO
    #elif XEGTAO_DEBUG == 2 && SSAO_QUALI > 0
        color.rgb = vec3(xeDebugAo); // debug: white world + real-time GTAO
    #elif XEGTAO_DEBUG == 3
        color.rgb = vec3(1.0); // debug: white world, no AO
    #elif XEGTAO_DEBUG == 4
        #if HQ_AO
            color.rgb = vec3(pow(clamp01(hqAoResult.x), SSAO_I * 0.004)); // debug: white world + screenshot GTAO (same curve as gameplay)
        #else
            color.rgb = vec3(1.0); // screenshot GTAO disabled: white world only
        #endif
    #endif

    if (any(isnan(waterRefColor)) || any(isinf(waterRefColor))) waterRefColor = vec3(0.0);
    waterRefColor = clamp(waterRefColor, vec3(0.0), vec3(65504.0));

#if HQ_AO
    #undef HQ_AO_SLOT
    #define HQ_AO_SLOT 3
    /* RENDERTARGETS: 0,5,9,16 */
#else
    /*DRAWBUFFERS:059*/
#endif
@ 28207 28267 2
    gl_FragData[1] = vec4(cloudLinearDepth, 0.0, 0.0, 1.0);
    gl_FragData[2] = vec4(waterRefColor, 1.0);
@ 28395 28521 10
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 4
        /* RENDERTARGETS: 0,5,9,4,16 */
#else
        /*DRAWBUFFERS:0594*/
#endif
        float reflectionStrength = sqrt(max(fresnelM * color.a, 0.0));
        if (unjittered) reflectionStrength = reflectionStrength <= 0.5 / 127.0 ? -1.0 : -reflectionStrength;
        gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionStrength);
@ 28542 28652 8
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 5
            /* RENDERTARGETS: 0,5,9,4,19,16 */
#else
            /* RENDERTARGETS: 0,5,9,4,19 */
#endif
            gl_FragData[4] = vec4(waterRefColor, 1.0);
@ 28691 28814 8
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 6
                /* RENDERTARGETS: 0,5,9,4,19,20,16 */
#else
                /* RENDERTARGETS: 0,5,9,4,19,20 */
#endif
                gl_FragData[5] = vec4(photonicsLightMask, 1.0, 1.0, 1.0);
@ 28912 28968 16
#if HQ_AO
                    #undef HQ_AO_SLOT
                    #define HQ_AO_SLOT 7
                    /* RENDERTARGETS: 0,5,9,4,19,20,18,16 */
#else
                    /* RENDERTARGETS: 0,5,9,4,19,20,18 */
#endif
                    gl_FragData[6] = vec4(lodShadow, 1.0, 1.0, 1.0);
                #else
#if HQ_AO
                    #undef HQ_AO_SLOT
                    #define HQ_AO_SLOT 6
                    /* RENDERTARGETS: 0,5,9,4,19,18,16 */
#else
                    /* RENDERTARGETS: 0,5,9,4,19,18 */
#endif
@ 29037 29181 0
@ 29264 29376 8
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 5
            /* RENDERTARGETS: 0,5,9,4,20,16 */
#else
            /* RENDERTARGETS: 0,5,9,4,20 */
#endif
            gl_FragData[4] = vec4(photonicsLightMask, 1.0, 1.0, 1.0);
@ 29414 29514 8
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 4
        /* RENDERTARGETS: 0,5,9,19,16 */
#else
        /* RENDERTARGETS: 0,5,9,19 */
#endif
        gl_FragData[3] = vec4(waterRefColor, 1.0);
@ 29549 29662 8
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 5
            /* RENDERTARGETS: 0,5,9,19,20,16 */
#else
            /* RENDERTARGETS: 0,5,9,19,20 */
#endif
            gl_FragData[4] = vec4(photonicsLightMask, 1.0, 1.0, 1.0);
@ 29748 29798 16
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 6
                /* RENDERTARGETS: 0,5,9,19,20,18,16 */
#else
                /* RENDERTARGETS: 0,5,9,19,20,18 */
#endif
                gl_FragData[5] = vec4(lodShadow, 1.0, 1.0, 1.0);
            #else
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 5
                /* RENDERTARGETS: 0,5,9,19,18,16 */
#else
                /* RENDERTARGETS: 0,5,9,19,18 */
#endif
@ 29863 29993 0
@ 30064 30166 12
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 4
        /* RENDERTARGETS: 0,5,9,20,16 */
#else
        /* RENDERTARGETS: 0,5,9,20 */
#endif
        gl_FragData[3] = vec4(photonicsLightMask, 1.0, 1.0, 1.0);
    #endif

    #if HQ_AO
        gl_FragData[HQ_AO_SLOT] = hqAoResult;
@ 31054 31135 1
        vlFactor = texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
