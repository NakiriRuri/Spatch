# shaders/program/gbuffers_entities.glsl
@ 13631 13631 7
    // Cushion vertices are TAA-jittered below. Encode rawAlbedoF0 as a non-negative
    // value so deferred1/composite keep the jitter and do not fall back to F0 = 0.8.
    // Other entities use the negative marker to mean unjittered.
    float reflectionDataAlpha = -1.0;
    #if defined FLICKERING_FIX && defined TAA
        if (entityId == 50136) reflectionDataAlpha = clamp(maxOf(rawAlbedoM), 0.02, 0.99);
    #endif
@ 14434 14515 1
            gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionDataAlpha);
@ 15426 15522 1
            gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionDataAlpha);
@ 16038 16134 1
            gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, reflectionDataAlpha);
