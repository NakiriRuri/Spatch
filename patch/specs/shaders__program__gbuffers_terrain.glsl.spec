# shaders/program/gbuffers_terrain.glsl
@ 19056 19178 1
        gl_FragData[2] = vec4(mat3(gbufferModelViewInverse) * normalM, clamp(maxOf(rawAlbedoM), 0.02, 0.99));
@ 19803 19925 1
        gl_FragData[2] = vec4(mat3(gbufferModelViewInverse) * normalM, clamp(maxOf(rawAlbedoM), 0.02, 0.99));
@ 22692 22726 1
    mat = GetReflectionMaterial(int(mc_Entity.x + 0.5));
