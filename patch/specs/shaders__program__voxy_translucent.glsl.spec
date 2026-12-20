# shaders/program/voxy_translucent.glsl
@ 2165 2165 3
#ifdef TAA
    #include "/lib/antialiasing/jitter.glsl"
#endif
@ 2908 2972 0
@ 3330 3370 1
        mat = GetReflectionMaterial(int(parameters.customId));
@ 4223 4394 2
    // Voxy LOD geometry is not subpixel-jittered; reconstruct it from the unjittered screen position.
    vec3 viewPos = ScreenToView(screenPos);
@ 8349 8480 1
                                        smoothnessG, geoNormal, color.rgb, shadowMult, highlightMult, enderDragonDead, vec2(0.0), vec3(0.0), vec3(0.0));
