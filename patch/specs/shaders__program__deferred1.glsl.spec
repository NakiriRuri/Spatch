# shaders/program/deferred1.glsl
@ 553 553 8



#if HQ_AO
// [N2] HQ AO helper: fragment-only, uses texCoord/texelCoord.
#include "/lib/lighting/hqAo.glsl"
#endif

@ 15143 15143 12
    // [N2] HQ AO result, only declared when enabled.
    #if HQ_AO
        vec4 hqAoResult = vec4(1.0, 0.0, 1.0, 1.0);
    #endif

    #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
        float xeDebugAo = 1.0;
        float xeWhiteAo = 1.0;
        vec3 xeDebugNormal = vec3(-1.0);
        vec2 xeDebugUV = vec2(-1.0);
    #endif

@ 16394 16394 4
        float xeBaseSsao = ssao; // captured before HQ AO so mode 2 compares the stock SSAO
        #if (XEGTAO > 0 || XEGTAO_DEBUG > 0) && SSAO_QUALI > 0
            xeWhiteAo = xeBaseSsao; // stock SSAO kept for the white comparison view
        #endif
@ 16395 16395 61
        // [GTAO] Screenshot mode: only while standing still with the GUI hidden.
        #if HQ_AO
            if (hideGUI == 1 && !isViewMoving() && z0 > 0.56 && z0 < 0.9999) {
                hqAoResult = HQ_AO_Accumulate(viewPos.xyz, lViewPos, z0, dither);
                ssao = pow(clamp01(hqAoResult.x), SSAO_I * 0.004);
            }
        #endif

        // [XeGTAO] Real-time horizon-based AO, computed in the fragment shader from depthtex1.
        // 0 off / 1..3 quality tiers applied; debug views are handled by XEGTAO_DEBUG below.
        #if (XEGTAO > 0 || XEGTAO_DEBUG == 2) && SSAO_QUALI > 0
            if (z0 > 0.56 && z0 < 0.9999) {
                float th = 1.0 / gbufferProjection[1][1];
                vec4 c0 = vec4(texCoord * 2.0 - 1.0, z0 * 2.0 - 1.0, 1.0);
                vec4 p0 = gbufferProjectionInverse * c0;
                vec3 xePos = p0.xyz / p0.w;
                vec3 xeN = normalize(cross(dFdx(xePos), dFdy(xePos)) + vec3(1e-7));
                float xeAo = 1.0;
                xeWhiteAo = xeBaseSsao;
                { // no camera-distance gate: AO is evaluated for every visible world pixel, like the stock SSAO
                    float xeOcc = 0.0;
                    float xeIgn = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
                    for (int d = 0; d < XEGTAO_DIRS; d++) {
                        float phi = (float(d) + xeIgn) * (6.2831853 / float(XEGTAO_DIRS));
                        vec2 dd = vec2(cos(phi), sin(phi));
                        float h = 0.0;
                        for (int i = 1; i <= XEGTAO_STEPS; i++) {
                            float fr = float(i) / float(XEGTAO_STEPS);
                            float rm = XEGTAO_RADIUS * fr * fr;
                            vec2 suv = texCoord + dd * rm / (2.0 * abs(xePos.z) * th);
                            if (suv.x < 0.0 || suv.x > 1.0 || suv.y < 0.0 || suv.y > 1.0) break;
                            float dz = texture2D(depthtex1, suv).r;
                            vec4 c1 = vec4(suv * 2.0 - 1.0, dz * 2.0 - 1.0, 1.0);
                            vec4 p1 = gbufferProjectionInverse * c1;
                            vec3 q = p1.xyz / p1.w;
                            vec3 vv = q - xePos;
                            float vl = length(vv);
                            if (vl < 1e-4 || vl > XEGTAO_RADIUS) break;
                            float cc = dot(vv / vl, xeN);
                            h = max(h, max(cc, 0.0) * (1.0 - vl / XEGTAO_RADIUS));
                        }
                        xeOcc += h;
                    }
                    xeAo = clamp(1.0 - xeOcc / float(XEGTAO_DIRS) * XEGTAO_STRENGTH * 1.5, 0.0, 1.0);
                }
                float xeAoFinal = pow(clamp01(xeAo), SSAO_I * 0.004);
                #if XEGTAO_DEBUG == 2
                    xeDebugAo = xeAoFinal; // white comparison view always gets the real XeGTAO term
                #endif
                #if XEGTAO > 0
                    ssao = xeAoFinal;
                #endif
            }
        #endif

        // [GTAO] Screenshot mode wins over XeGTAO so the still+GUI-hidden frame uses the highest quality values.
        #if HQ_AO
            if (hideGUI == 1 && !isViewMoving() && z0 > 0.56 && z0 < 0.9999) {
                ssao = pow(clamp01(hqAoResult.x), SSAO_I * 0.004);
            }
        #endif
@ 28141 28141 11
    #if XEGTAO_DEBUG == 1 && SSAO_QUALI > 0
        color.rgb = (xeWhiteAo >= 0.0) ? vec3(xeWhiteAo) : vec3(1.0, 0.0, 1.0); // debug: white world + stock SSAO
    #elif XEGTAO_DEBUG == 2 && SSAO_QUALI > 0
        color.rgb = (xeDebugAo >= 0.0) ? vec3(xeDebugAo) : vec3(1.0, 0.0, 1.0); // debug: white world + XeGTAO
    #elif XEGTAO_DEBUG == 3
        color.rgb = vec3(1.0); // debug: white world, no AO
    #endif
#if HQ_AO
    #define HQ_AO_SLOT 2
    /* RENDERTARGETS: 0,5,16 */
#else
@ 28164 28164 1
#endif
@ 28395 28395 4
#if HQ_AO
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,4,16 */
#else
@ 28423 28423 1
#endif
@ 28542 28542 4
#if HQ_AO
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,4,19,16 */
#else
@ 28584 28584 1
#endif
@ 28691 28691 4
#if HQ_AO
                #define HQ_AO_SLOT 5
                /* RENDERTARGETS: 0,5,4,19,20,16 */
#else
@ 28740 28740 1
#endif
@ 28912 28912 4
#if HQ_AO
                    #define HQ_AO_SLOT 6
                    /* RENDERTARGETS: 0,5,4,19,20,18,16 */
#else
@ 28968 28968 1
#endif
@ 29059 29059 4
#if HQ_AO
                    #define HQ_AO_SLOT 5
                    /* RENDERTARGETS: 0,5,4,19,18,16 */
#else
@ 29112 29112 1
#endif
@ 29264 29264 4
#if HQ_AO
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,4,20,16 */
#else
@ 29306 29306 1
#endif
@ 29414 29414 4
#if HQ_AO
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,19,16 */
#else
@ 29450 29450 1
#endif
@ 29549 29549 4
#if HQ_AO
            #define HQ_AO_SLOT 4
            /* RENDERTARGETS: 0,5,19,20,16 */
#else
@ 29592 29592 1
#endif
@ 29748 29748 4
#if HQ_AO
                #define HQ_AO_SLOT 5
                /* RENDERTARGETS: 0,5,19,20,18,16 */
#else
@ 29798 29798 1
#endif
@ 29881 29881 4
#if HQ_AO
                #define HQ_AO_SLOT 4
                /* RENDERTARGETS: 0,5,19,18,16 */
#else
@ 29928 29928 1
#endif
@ 30064 30064 4
#if HQ_AO
        #define HQ_AO_SLOT 3
        /* RENDERTARGETS: 0,5,20,16 */
#else
@ 30100 30100 1
#endif
@ 30177 30177 4

    #if HQ_AO
        gl_FragData[HQ_AO_SLOT] = hqAoResult;
    #endif
