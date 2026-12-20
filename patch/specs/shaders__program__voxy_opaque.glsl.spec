# shaders/program/voxy_opaque.glsl
@ 3350 3390 1
        mat = GetReflectionMaterial(int(parameters.customId));
@ 4271 4442 2
    // Voxy LOD geometry is not subpixel-jittered; reconstruct it from the unjittered screen position.
    vec3 viewPos = ScreenToView(screenPos);
