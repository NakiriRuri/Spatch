# shaders/lib/common.glsl
@ 1577 1577 8
    #define WORLD_SPACE_SHAPES 1 //[-1 1]
    #define WSR_VOLUME_HEIGHT 64 //[64 128 256]
    #define WORLD_SPACE_SMOOTH_LIGHTING 1 //[-1 1]
    #define WORLD_SPACE_LIGHTING_ATLAS -1 //[-1 1]
    #define WSR_LIGHTING_RES 16 //[8 16]
    #define WSR_REBUILD_PERCENT 12.5 //[5.0 10.0 12.5 25.0 50.0 100.0]

    #include "/lib/voxelization/reflectionShapeDefinitions.glsl"
@ 1871 1871 5
            #define ACT_BRICK_FLAGS
            #ifdef ACT_BRICK_FLAGS
                #define ACT_BRICK_SKIP
                #define ACT_BRICK_SKIP_LOOKUP
            #endif
@ 2326 2326 2
                #define WORLD_SPACE_PLAYER_EQUIPMENT -1 //[-1 1]
                #define WORLD_SPACE_SKY_OBJECTS 1 //[-1 1]
@ 16395 16443 1
    #define PHOTONICS_LIGHTING_MODE 0 //[0 1 2] // 0 for wsr-fixes merge: colortex9 is used by WSR reflections; photonics compatibility dropped
@ 38920 38964 1
        #define ACT_CORNER_LEAK_FIX_ALL_PASSES
@ 46157 46157 7
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && WORLD_SPACE_PLAYER_REF == 1 && WORLD_SPACE_PLAYER_EQUIPMENT == 1 && HIDE_ARMOR == 0
        #define WSR_PLAYER_EQUIPMENT
    #endif
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && WORLD_SPACE_SKY_OBJECTS == 1
        #define WSR_SKY_OBJECTS
    #endif

@ 46434 46434 4
    #if SR_ENABLE
        #include "/lib/misc/superResolution.glsl"
    #endif

@ 50696 50696 1
        ivec3 previousCameraPositionBestInt = previousCameraPositionInt;
@ 50925 50925 1
        #define ACT_TRACK_CAMERA_DELTA
@ 50993 50993 1
        ivec3 previousCameraPositionBestInt = ivec3(floor(previousCameraPosition));
@ 53506 53557 6
        #ifdef WSR_ATLAS_BAKE
            // Intel's compiler crashes on global initializers over non-const globals.
            ivec2 texelCoord;
        #else
            ivec2 texelCoord = ivec2(gl_FragCoord.xy);
        #endif
@ 55853 55853 16

#if defined COMPOSITE && WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && WORLD_SPACE_SHAPES > 0 && (BLOCK_REFLECT_QUALITY >= 2 || WATER_REFLECT_QUALITY >= 1)
    #define WSR_SPLIT_ENABLED
    #define WSR_PRECISE precise
#else
    #define WSR_PRECISE
#endif
#if defined IRIS_FEATURE_BLOCK_EMISSION_ATTRIBUTE
    #define WSR_REFLECTION_SCALE REFLECTION_RES
#else
    #define WSR_REFLECTION_SCALE 1.0
#endif

#if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && WORLD_SPACE_SHAPES > 0 && WORLD_SPACE_LIGHTING_ATLAS > 0 && BLOCKLIGHT_FLICKERING == 0 && RP_MODE <= 1 && (BLOCK_REFLECT_QUALITY >= 2 || WATER_REFLECT_QUALITY >= 1)
    #define WSR_LIGHTING_ATLAS_ACTIVE
#endif
