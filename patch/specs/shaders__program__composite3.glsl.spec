# shaders/program/composite3.glsl
@ 369 369 4
#if SR_ENABLE
    #include "/lib/misc/motionVectors.glsl"
#endif

@ 8344 8344 2
#include "/lib/misc/sundialDof.glsl"

@ 8534 8534 4
    #if SR_ENABLE
        vec2 srMotionVector = GetMotionVector(gl_FragCoord.xy / vec2(viewWidth, viewHeight), texelCoord);
    #endif

@ 9747 9793 5
            #if DOF_TECHNIQUE > 0 && WORLD_BLUR == 2
                DoWorldBlurSundial(color, z1);
            #else
                DoWorldBlur(color, z1, lViewPos);
            #endif
@ 10341 10365 5
    #if SR_ENABLE
        /* RENDERTARGETS:0,17 */
    #else
        /* DRAWBUFFERS:0 */
    #endif
@ 10404 10404 3
    #if SR_ENABLE
        gl_FragData[1] = vec4(srMotionVector, 0.0, 1.0);
    #endif
