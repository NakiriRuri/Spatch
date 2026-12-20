# shaders/program/gbuffers_water.glsl
@ 3131 3131 3
#ifdef TAA
    #include "/lib/antialiasing/jitter.glsl"
#endif
@ 3478 3478 3
#if WORLD_SPACE_REFLECTIONS > 0
    vec3 reflectionBackgroundContribution = vec3(0.0);
#endif
@ 3928 3992 0
@ 6958 7027 1
        float cloudLinearDepth = texelFetch(gaux2, texelCoord, 0).r;
@ 12085 12218 1
                                        smoothnessG, geoNormal, color.rgb, shadowMult, highlightMult, enderDragonDead, texelOffset, vec3(0.0), vec3(0.0));
@ 14049 14049 11
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
        // 1.0 in colortex4.a means no reflection, so cap at the just below the largest RGBA16_SNORM value
        float reflectionStrength = min(sqrt(fresnelM * color.a * fogAlpha), 32766.0 / 32767.0);
        // WSR: colortex8 holds the reflection background (rgb) covered by SSR (a), premultiplied by fresnel/translucency/fog
        vec3 reflectionOutput = reflectionBackgroundContribution * fresnelM * color.a * fogAlpha;
    #else
        float reflectionStrength = sqrt(fresnelM * color.a * fogAlpha);
        // Legacy (non world-space) path: keep dev3's reflection-image output for BETTER_LABPBR refractions
        vec3 reflectionOutput = reflection.rgb * fresnelM * color.a * fogAlpha;
    #endif

@ 14598 14816 2
                gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionStrength);
                gl_FragData[4] = vec4(reflectionOutput, reflection.a);
@ 14937 15155 2
                gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionStrength);
                gl_FragData[4] = vec4(reflectionOutput, reflection.a);
@ 15428 15630 2
        gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionStrength);
        gl_FragData[4] = vec4(reflectionOutput, reflection.a);
@ 17526 17560 1
    mat = GetReflectionMaterial(int(mc_Entity.x + 0.5));
