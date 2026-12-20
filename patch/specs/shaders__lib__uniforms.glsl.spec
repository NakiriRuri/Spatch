# shaders/lib/uniforms.glsl
@ 3374 3374 1
uniform sampler2D colortex9;
@ 3551 3580 0
@ 6279 6279 3
    #ifdef ACT_BRICK_SKIP_LOOKUP
        uniform usampler3D actBrick_sampler;
    #endif
@ 6516 6516 5
    #ifdef WSR_SKY_OBJECTS
        uniform sampler2D celestialSunTex;
        uniform sampler2D celestialMoonTex;
    #endif

@ 6592 6592 1
    uniform usampler3D wsr_coarse_sampler;
@ 6676 6676 3
        #ifdef WSR_PLAYER_EQUIPMENT
            uniform sampler2D playerEquipment_sampler;
        #endif
