# shaders/program/gbuffers_hand.glsl
@ 10481 10565 1
        gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, -1.0);
@ 11183 11267 1
        gl_FragData[3] = vec4(mat3(gbufferModelViewInverse) * normalM, -1.0);
