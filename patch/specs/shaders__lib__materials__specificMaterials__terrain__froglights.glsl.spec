# shaders/lib/materials/specificMaterials/terrain/froglights.glsl
@ 107 383 2
    float blockRes = max(absMidCoordPos.x * atlasSize.x, 1.0);
    vec2 signMidCoordPosM = abs((floor((signMidCoordPos + 1.0) * blockRes) + 0.5) / blockRes - 1.0);
