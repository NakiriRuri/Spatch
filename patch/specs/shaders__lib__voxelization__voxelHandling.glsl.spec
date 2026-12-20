# shaders/lib/voxelization/voxelHandling.glsl
@ 253 253 3
#ifndef SKY_HEIGHT_VOXEL_HANDLING
                            if (mat == 10009 || mat == 10011) { // Leaves
#else
@ 339 339 1
#endif
@ 1183 1183 25
#ifndef SKY_HEIGHT_VOXEL_HANDLING
                            if (mat == 10068) { // Lava
                                vec3 vertexPos = PlayerToSceneVoxel(ModelToScenePos(gl_Vertex.xyz));
                                float height = vertexPos.y - floor(voxelPos.y);
                                if (abs(normal.y) > 0.1) {
                                    if ((normal.y > 0.0) == (height < 0.01)) return;
                                    normal = vec3(0.0, sign(normal.y), 0.0);
                                    // Flow rotates the top UVs...
                                    textureRad.x = length(textureRad * vec2(atlasSize)) * 0.70710678 / atlasSize.x;
                                    textureRad.y = textureRad.x * atlasSize.x / atlasSize.y;
                                    origin = mc_midTexCoord.xy - textureRad;
                                    if (normal.y > 0.0) {
                                        vec2 corner = 0.5 - (vertexPos.xz - floor(voxelPos.xz));
                                        vec2 uvCorner = (texCoord - mc_midTexCoord.xy) * vec2(atlasSize);
                                        lavaTextureRotation = atan(corner.x * uvCorner.y - corner.y * uvCorner.x, dot(corner, uvCorner));
                                    }
                                } else {
                                    origin.y = texCoord.y - 2.0 * textureRad.x * atlasSize.x / atlasSize.y * (1.0 - height);
                                }
                            } else if (mat == 10070) { // Lava (dev3 extended ID)
                                if (abs(dot(textureRad, vec2(atlasSize.x, -atlasSize.y))) < 6.5)
                                    storeToAllFaces = true;
                                else return;
                            }
#else
@ 1495 1495 1
#endif
@ 2457 2457 8
#ifndef SKY_HEIGHT_VOXEL_HANDLING
                            if (mat == 10113) { // Mangrove roots
                                // Block is super slow in WSR, remove internal quads!
                                vec3 local = PlayerToSceneVoxel(position) - floor(voxelPos);
                                if (dot(local - 0.5, normal) < 0.49) return;
                                doSolidBlockCheck = false;
                            }
#endif
@ 2972 3158 8
#ifndef SKY_HEIGHT_VOXEL_HANDLING
                            if (grassSide) { // Grass Block Side Overlay
                                if (texture2DLod(tex, mc_midTexCoord.xy, 0.0).a < 0.5) {
                                    if (!primaryVertex) return;
                                    StoreGrassSideOverlay(ivec3(voxelPos), round(normal), origin, textureRad.x,
                                                          GetReflectionFaceOrientation(round(normal), at_tangent));
                                    return;
                                }
@ 3188 3188 1
#endif
@ 12532 12741 0
@ 18085 18285 0
