# shaders/lib/voxelization/SSBOs/playerVerticesBuffer.glsl
@ 57 57 10
#ifdef WSR_PLAYER_EQUIPMENT
    #include "/lib/voxelization/playerEquipmentSettings.glsl"
    struct playerEquipmentTriangle {
        vec4 barycentricU;
        vec4 barycentricV;
        uvec4 tileUVs;
        uvec4 vertexColors;
    };
#endif

@ 368 368 11
    #ifdef WSR_PLAYER_EQUIPMENT
        uint equipmentPadding;
        uint equipmentCount;
        uint equipmentOverflow;
        ivec4 equipmentGroupMin[PLAYER_EQUIPMENT_GROUP_COUNT];
        ivec4 equipmentGroupMax[PLAYER_EQUIPMENT_GROUP_COUNT];
        vec4 equipmentPlanes[PLAYER_EQUIPMENT_CAPACITY];
        playerEquipmentTriangle equipmentTriangles[PLAYER_EQUIPMENT_CAPACITY];
        ivec4 equipmentMin, equipmentMax;
        ivec4 playerMin, playerMax;
    #endif
