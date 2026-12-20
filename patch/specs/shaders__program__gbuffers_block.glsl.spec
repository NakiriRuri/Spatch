# shaders/program/gbuffers_block.glsl
@ 3833 3833 1
    int blockEntityMat = GetReflectionMaterial(blockEntityId);
@ 8284 8348 1
        if (blockEntityMat == 5024 || blockEntityMat == 5025) { // End Portal, End Gateway
@ 8569 8622 1
        } else if (isSign(blockEntityMat)) { // Signs
@ 11206 11318 1
        if (isSign(blockEntityMat)) lightAlbedo = vec3(0.0); // fix glowing sign text affecting blocklight color
@ 11675 11723 1
        ColorCodeProgram(color, blockEntityMat);
@ 12805 12884 1
        reflectNormalAlpha = clamp(maxOf(rawAlbedoM), 0.02, 0.99);
@ 15821 15821 1
    int blockEntityMat = GetReflectionMaterial(blockEntityId);
@ 16623 16725 1
        if ((blockEntityMat == 5024 || blockEntityMat == 5025) && length((gl_ModelViewMatrix * gl_Vertex).xyz) < 28) // end portal
@ 16813 16879 1
        /*if (blockEntityMat == 5024) { // End Portal, End Gateway
@ 17032 17078 1
        if (blockEntityMat == 5008) { // Chest
