# shaders/lib/materials/materialHandling/terrainIPBR.glsl
@ 16666 16742 3
                                    #ifndef DURING_WORLDSPACE_REF
                                        color = texture2DLod(tex, texCoord, 0);
                                    #endif
@ 35502 35502 6
                                    #ifdef WSR_TERRAIN_SHADING
                                        if (grassSideMaterial.x >= 0.0) {
                                            smoothnessG = grassSideMaterial.x;
                                            snowMinNdotU = grassSideMaterial.y;
                                        } else
                                    #endif
@ 82685 83249 12
                                        #if (defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING) && !defined IPBR_COMPAT_MODE
                                            #ifdef WSR_TERRAIN_SHADING
                                                // Reflection shading has no blockUV attribute; keep WSR's world-space fallback.
                                                vec3 worldPos = playerPos.xyz + cameraPosition.xyz;
                                                vec3 blockPos = abs(fract(worldPos) - vec3(0.5));
                                                float maxBlockPos = max(blockPos.x, max(blockPos.y, blockPos.z));
                                            #else
                                                // vec3 worldPos = playerPos.xyz + cameraPosition.xyz;
                                                // vec3 blockPos = abs(fract(worldPos) - vec3(0.5));
                                                // float maxBlockPos = max(blockPos.x, max(blockPos.y, blockPos.z));
                                                float maxBlockPos = maxOf(abs(fract(blockUV) - vec3(0.5))); // change to blockUV to make it work with colorwheel
                                            #endif
@ 101846 101910 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 110612 110673 1
                                    #if !defined IPBR_COMPAT_MODE && !defined DURING_WORLDSPACE_REF
@ 118187 118251 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 119209 119269 1
                                    #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 120918 120978 1
                                    #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 122662 122759 1
                                    #if (defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING) && !defined GBUFFERS_COLORWHEEL
@ 124745 124800 1
                                    #if !defined VOXY_PATCH && !defined DURING_WORLDSPACE_REF
@ 159030 159122 1
                                    #if ANISOTROPIC_FILTER > 0 && !defined IPBR_COMPAT_MODE && !defined DURING_WORLDSPACE_REF
@ 161187 161247 1
                                    #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 165394 165458 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 172662 172726 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 174386 174450 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 185857 185921 1
                                    #if ANISOTROPIC_FILTER == 0 || defined DURING_WORLDSPACE_REF
@ 191267 191331 1
                                    #if ANISOTROPIC_FILTER == 0 || defined DURING_WORLDSPACE_REF
@ 191782 191884 1
                                            #if (defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING) && !defined IPBR_COMPAT_MODE
@ 193610 193674 1
                                    #if ANISOTROPIC_FILTER == 0 || defined DURING_WORLDSPACE_REF
@ 194184 194286 1
                                            #if (defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING) && !defined IPBR_COMPAT_MODE
@ 201425 201485 1
                                    #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 218689 218753 1
                                        #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 219006 219066 1
                                    #if defined GBUFFERS_TERRAIN || defined WSR_TERRAIN_SHADING
@ 221414 221486 1
                                    if (mat == 10993) { // Sulfur Spike
@ 226769 226793 24
#if defined DURING_WORLDSPACE_REF
    else { // Terrain portions of block entities: signs, beds, bell, and models baked by Enhanced Block Entities
        if (mat == 5004 || mat == 5016) noSmoothLighting = true;
        else if (mat == 5008) { // Chest
            noSmoothLighting = true;
            smoothnessG = pow2(color.g);
        } else if (mat == 5012) { // Ender Chest
            noSmoothLighting = true;
            float factor = min(pow2(color.g), 0.25);
            smoothnessG = factor * 2.0;
            if (color.g > color.r || color.b > color.g)
                emission = pow2(factor) * 20.0;
            emission += 0.35;
        } else if (mat == 5028) {
            if (color.r + color.g > color.b + 0.5) {
                #include "/lib/materials/specificMaterials/terrain/goldBlock.glsl"
            } else {
                #include "/lib/materials/specificMaterials/terrain/stone.glsl"
            }
        } else if (mat == 5032) { // Copper Chest
            #include "/lib/materials/specificMaterials/terrain/copperBlock.glsl"
        }
    }
#elif defined GBUFFERS_TERRAIN
@ 226931 226964 1
        int blockEntityMat = mat;
