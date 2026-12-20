# shaders/program/composite1.glsl
@ 8396 8467 27
            vec4 compositeReflection = texture2D(colortex7, texCoordM);

            #if defined PBR_REFLECTIONS && REFLECTION_RES < 0.6
                // Depth-aware reconstruction for half resolution reflections
                if (z0 == z1) {
                    ivec2 wsrRes = max(ivec2(vec2(view) * REFLECTION_RES), ivec2(1));
                    vec2 samplePos = texCoordM * vec2(wsrRes);
                    ivec2 base = ivec2(floor(samplePos - 0.5));
                    vec2 weights = fract(samplePos - 0.5);
                    float curDepth = GetLinearDepth(z0);
                    vec4 accum = vec4(0.0);
                    float accumWeight = 0.0;
                    for (int iy = 0; iy < 2; iy++) {
                        for (int ix = 0; ix < 2; ix++) {
                            ivec2 p = clamp(base + ivec2(ix, iy), ivec2(0), wsrRes - 1);
                            vec4 sampleRef = texelFetch(colortex7, p, 0);
                            float spatialWeight = (ix == 0 ? 1.0 - weights.x : weights.x)
                                                * (iy == 0 ? 1.0 - weights.y : weights.y);
                            float depthWeight = 1.0 - smoothstep(0.002, 0.006, abs(sampleRef.a - curDepth));
                            float weight = spatialWeight * depthWeight;
                            accum += sampleRef * weight;
                            accumWeight += weight;
                        }
                    }
                    if (accumWeight > 0.0001) compositeReflection = accum / accumWeight;
                }
            #endif
@ 8603 8647 1
                if (REFLECTION_RES < 0.6 && compositeReflection.a <= 0.0001) {
@ 8884 8884 1
                    vec4 refSamples[4];
@ 8934 9168 11
                        refSamples[i] = texture2D(colortex7, texCoordM + refOffsets[i] * 1.5 / view);
                    }

                    float gapAlpha = compositeReflection.a * 1.01;
                    for (int i = 0; i < 2; i++) {
                        vec4 refA = refSamples[i];
                        vec4 refB = refSamples[3 - i];
                        if (min(refA.a, refB.a) > gapAlpha) {
                            compositeReflection = refA.a > refB.a ? refA : refB;
                            gapAlpha = compositeReflection.a * 1.01;
                        }
@ 9228 9345 2
            float fresnelM = pow2(texture2D(colortex4, texCoordM).a); // including attenuation through fog and clouds
            bool validReflectionStrength = abs(fresnelM - 0.5) < 0.5;
@ 9346 9346 1
            float reflectionFade = 1.0;
@ 9403 9476 2
                reflectionFade = 1.0 - smoothstep(0.8, 1.05, lViewPos / far);
                fresnelM *= reflectionFade;
@ 9496 9624 1
            if (validReflectionStrength && abs(fresnelM - 0.5) < 0.5) {
@ 10922 11487 7
                        vec4 reflectionBackground = texture2D(colortex8, texCoordM);
                        vec3 reflectedComposite = compositeReflection.rgb * fresnelM * (1.0 - reflectionBackground.a);
                        color = max(color - reflectionBackground.rgb * compositeReflection.a * reflectionFade, vec3(0.0));
                        #ifdef REFLECTION_LIGHT_PURKINJE
                            reflectionLight = 2.0 * length(reflectedComposite);
                        #endif
                        color += reflectedComposite;
@ 21914 21954 1
                vlFactorM = texelFetch(colortex5, texelCoord, 0).r;
@ 22045 22117 1
            gl_FragData[1] = vec4(vlFactorM, 0.0, 0.0, 1.0);
@ 22206 22278 1
            gl_FragData[1] = vec4(vlFactorM, 0.0, 0.0, 1.0);
@ 22923 23008 1
            vlFactor = texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
