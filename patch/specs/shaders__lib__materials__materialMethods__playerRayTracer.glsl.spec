# shaders/lib/materials/materialMethods/playerRayTracer.glsl
@ 2561 2688 15
struct playerEquipmentHit {
    int material;
    vec3 position;
    vec2 texCoord;
    vec2 tileSize;
    vec4 tint;
};

#ifdef WSR_PLAYER_EQUIPMENT
    #include "/lib/materials/materialMethods/playerEquipmentRayTracer.glsl"
#endif

bool rayTracePlayer(vec3 playerPos, vec3 rayDir, float wsrTraceLength, out vec3 albedo, out vec3 normal, out playerEquipmentHit equipmentHit, out float emission) {
    equipmentHit.material = 0;
    emission = 0.0;
@ 2760 2760 4
    #ifdef WSR_PLAYER_EQUIPMENT
        if (!rayHitsBox(aabbPos, safeRcp(rayDir),
                playerVerticesSSBO.playerMin.xyz, playerVerticesSSBO.playerMax.xyz, tMin * 1000.0)) return false;
    #endif
@ 2761 4285 12

    // Body parts in quad order: head, right hand, left leg, left hand, right leg, torso
    uint parts = uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.headMin, playerVerticesSSBO.headMax))
               | uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.rightHandMin, playerVerticesSSBO.rightHandMax)) << 1u
               | uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.leftLegMin, playerVerticesSSBO.leftLegMax)) << 2u
               | uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.leftHandMin, playerVerticesSSBO.leftHandMax)) << 3u
               | uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.rightLegMin, playerVerticesSSBO.rightLegMax)) << 4u
               | uint(intersectsAABB(aabbPos, rayDir, playerVerticesSSBO.torsoMin, playerVerticesSSBO.torsoMax)) << 5u;
    // Skipping a missed part moves i, so the compiler keeps one loop instead of 72 unrolled quad tests
    for (int i = 0; i < 72; i++) {
        if ((parts >> uint(i / 12) & 1u) == 0u) { i += 11; continue; }
        CheckQuadAt(i, playerPos, rayDir, albedo, tMin, normal, emission);
@ 4292 4292 4
    #ifdef WSR_PLAYER_EQUIPMENT
        rayTracePlayerEquipment(playerPos, rayDir, tMin, albedo, normal, equipmentHit);
    #endif

