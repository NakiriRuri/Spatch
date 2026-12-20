# shaders/program/final.glsl
@ 761 761 6
#if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
    #include "/lib/voxelization/reflectionVoxelVolume.glsl"
    #define SSBO_QUALIFIER
    #include "/lib/voxelization/SSBOs/blockDataBuffer.glsl"
#endif

@ 22617 22617 15
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0
        if (ReflectionStorageAvailable()) {
            int cornerPixel = int(gl_FragCoord.x) + int(gl_FragCoord.y) * int(viewWidth);
            if (cornerPixel < 64) {
                #if WORLD_SPACE_SHAPES > 0
                    int cornerIndex = 2 * ((frameCounter * 64 + cornerPixel) % int(lavaCornerHashCapacity));
                    blockDataSSBO.words[reflectionLavaBase + cornerIndex + 1] = 0u;
                #else
                    int cornerIndex = (frameCounter * 64 + cornerPixel) % lavaCornerCount;
                #endif
                blockDataSSBO.words[reflectionLavaBase + cornerIndex] = 0u;
            }
        }
    #endif

