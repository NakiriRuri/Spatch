# shaders/program/shadow.glsl
@ 11091 11091 8
#if COLORED_LIGHTING_INTERNAL > 0 && WORLD_SPACE_REFLECTIONS_INTERNAL > 0
    #if defined SHADOW_TERRAIN_PROGRAM
        #define WSR_TERRAIN_CAPTURE
    #elif !defined SHADOW_WATER_PROGRAM && !defined SHADOW_ENTITIES_PROGRAM && !defined SHADOW_COLORWHEEL && WORLD_SPACE_PLAYER_REF == 1 && !defined WSR_PLAYER_EQUIPMENT
        #define WSR_PLAYER_CAPTURE
    #endif
#endif

@ 11106 11132 3
#ifndef SHADOW_ENTITIES_PROGRAM
    attribute vec4 mc_Entity;
#endif
@ 11163 11163 4
#if defined WSR_TERRAIN_CAPTURE
    attribute vec4 at_tangent;
#endif

@ 11308 11308 3
    #ifdef ACT_BRICK_SKIP
        writeonly uniform uimage3D actBrick_img;
    #endif
@ 11399 11444 1
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined WSR_TERRAIN_CAPTURE
@ 11536 11536 1
        writeonly uniform uimage3D wsr_coarse_img;
@ 12183 12228 1
    #ifdef WSR_TERRAIN_CAPTURE
@ 12788 12788 10
#if defined SHADOW_ENTITIES_PROGRAM && defined WSR_PLAYER_EQUIPMENT || defined WSR_PLAYER_CAPTURE
    #define SSBO_QUALIFIER
    #include "/lib/voxelization/SSBOs/playerVerticesBuffer.glsl"
    #include "/lib/voxelization/playerVoxelization.glsl"
#endif

#ifdef SHADOW_ENTITIES_PROGRAM
    flat out int playerShadowVertexID;
#endif

@ 12915 12949 7
    #ifdef SHADOW_ENTITIES_PROGRAM
        int rawMat = 0;
        playerShadowVertexID = gl_VertexID;
    #else
        int rawMat = int(mc_Entity.x + 0.5);
    #endif
    mat = GetReflectionMaterial(rawMat);
@ 13596 13630 4
    #if defined CONNECTED_GLASS_EFFECT && defined SHADOW_ENTITIES_PROGRAM
        signMidCoordPos = vec2(0.0);
        absMidCoordPos = vec2(0.0);
    #elif defined CONNECTED_GLASS_EFFECT
@ 13855 13887 1
    #if defined PERPENDICULAR_TWEAKS && !defined SHADOW_ENTITIES_PROGRAM
@ 14649 14649 18
        #ifndef SHADOW_COLORWHEEL
            bool solidTerrain = any(equal(ivec3(renderStage), ivec3(
                MC_RENDER_STAGE_TERRAIN_SOLID,
                MC_RENDER_STAGE_TERRAIN_CUTOUT,
                MC_RENDER_STAGE_TERRAIN_CUTOUT_MIPPED
            )));
        #else
            bool solidTerrain = true;
        #endif

        #ifdef WSR_TERRAIN_CAPTURE
            if (solidTerrain && mat == 10068) UpdateLavaHeightMap();
            #if WORLD_SPACE_SHAPES > 0
                if (solidTerrain && GetReflectionShapeFamily(rawMat) > 0)
                    UpdateReflectionShape(rawMat, at_tangent);
            #endif
        #endif

@ 14685 15058 0
@ 15247 15426 0
@ 15584 15631 1
                    if (!solidTerrain) UpdatePuddleVoxelMap(mat);
@ 16327 16496 1
                        lightId = GetVoxelIDs(GetReflectionMaterial(currentRenderedItemId)); // items which are not in item.properties and come from block.properties (needed for glowing ores)
@ 17160 17277 4
                                VoxelMapAtomicMax(ivec3(voxelPos), uint(lightId) + ITEM_LIGHT_VOXEL_OFFSET);
                                #ifdef ACT_BRICK_SKIP
                                    MarkNonDeterministicLightSource(ivec3(voxelPos));
                                #endif
@ 17709 17824 4
                            VoxelMapAtomicMax(ivec3(voxelPos), uint(lightId) + ENTITY_LIGHT_VOXEL_OFFSET);
                            #ifdef ACT_BRICK_SKIP
                                MarkNonDeterministicLightSource(ivec3(voxelPos));
                            #endif
@ 17919 17919 6
        #ifdef WSR_TERRAIN_CAPTURE
            if (solidTerrain && (GetReflectionShapeFamily(rawMat) == 0 || WORLD_SPACE_SHAPES <= 0)) {
                vec3 normal = mat3(shadowModelViewInverse) * gl_NormalMatrix * gl_Normal;
                UpdateSceneVoxelMap(rawMat, normal, position.xyz);
            }
        #endif
@ 17920 18000 1
        #if defined WSR_PLAYER_CAPTURE || defined SHADOW_ENTITIES_PROGRAM && defined WSR_PLAYER_EQUIPMENT
