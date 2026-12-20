# shaders/program/gbuffers_textured.glsl
@ 2670 2739 1
        float cloudLinearDepth = texelFetch(gaux2, texelCoord, 0).r;
@ 14960 15011 1
        gl_FragData[3] = vec4(0.0, 1.0, 0.0, -1.0);
