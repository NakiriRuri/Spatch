# shaders/lib/lighting/blocklightSSS.glsl
@ 243 415 3
    ivec3 storageOffset = GetCurrentLightStorageOffset();
    if (int(framemod2) == 0) return pow(max(vec3(0.0), GetFilteredLightVolume(pos, floodfill_sampler_copy, storageOffset).rgb), vec3(lightCurve));
    return pow(max(vec3(0.0), GetFilteredLightVolume(pos, floodfill_sampler, storageOffset).rgb), vec3(lightCurve));
