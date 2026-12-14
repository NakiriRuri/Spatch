# shaders/program/deferred1.glsl
@ 553 553 12



#if HQ_AO
// Screenshot AO helper: fragment-only, uses texCoord/texelCoord.
#include "/lib/lighting/hqAo.glsl"
#endif

#if (XEGTAO > 0 || XEGTAO_DEBUG == 2) && SSAO_QUALI > 0
#include "/lib/lighting/xegtao.glsl"
#endif

@ 15143 15143 10
    // Screenshot AO result, only declared when enabled.
    #if HQ_AO
        vec4 hqAoResult = vec4(1.0, 0.0, 1.0, 1.0);
    #endif

    #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
        float xeDebugAo = 1.0;
        float xeWhiteAo = 1.0;
    #endif

@ 16394 16395 31
        float xeBaseSsao = ssao; // captured before HQ AO so mode 2 compares the stock SSAO
        #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
            xeWhiteAo = xeBaseSsao; // stock SSAO kept for the white comparison view
        #endif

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
@ 28141 28141 18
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
#if HQ_AO
    #undef HQ_AO_SLOT
    #define HQ_AO_SLOT 2
    /* RENDERTARGETS: 0,5,16 */
#else
@ 28164 28164 1
#endif
@ 28395 28395 5
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,4,16 */
#else
@ 28423 28423 1
#endif
@ 28542 28542 5
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,4,19,16 */
#else
@ 28584 28584 1
#endif
@ 28691 28691 5
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 5
                /* RENDERTARGETS: 0,5,4,19,20,16 */
#else
@ 28740 28740 1
#endif
@ 28912 28912 5
#if HQ_AO
                    #undef HQ_AO_SLOT
                    #define HQ_AO_SLOT 6
                    /* RENDERTARGETS: 0,5,4,19,20,18,16 */
#else
@ 28968 28968 1
#endif
@ 29059 29059 5
#if HQ_AO
                    #undef HQ_AO_SLOT
                    #define HQ_AO_SLOT 5
                    /* RENDERTARGETS: 0,5,4,19,18,16 */
#else
@ 29112 29112 1
#endif
@ 29264 29264 5
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,4,20,16 */
#else
@ 29306 29306 1
#endif
@ 29414 29414 5
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,19,16 */
#else
@ 29450 29450 1
#endif
@ 29549 29549 5
#if HQ_AO
            #undef HQ_AO_SLOT
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,19,20,16 */
#else
@ 29592 29592 1
#endif
@ 29748 29748 5
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 5
                /* RENDERTARGETS: 0,5,19,20,18,16 */
#else
@ 29798 29798 1
#endif
@ 29881 29881 5
#if HQ_AO
                #undef HQ_AO_SLOT
                #define HQ_AO_SLOT 4
                /* RENDERTARGETS: 0,5,19,18,16 */
#else
@ 29928 29928 1
#endif
@ 30064 30064 5
#if HQ_AO
        #undef HQ_AO_SLOT
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,20,16 */
#else
@ 30100 30100 1
#endif
@ 30166 30166 4
    #endif

    #if HQ_AO
        gl_FragData[HQ_AO_SLOT] = hqAoResult;
