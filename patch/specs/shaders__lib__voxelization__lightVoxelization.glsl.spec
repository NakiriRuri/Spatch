# shaders/lib/voxelization/lightVoxelization.glsl
@ 125 125 4
    #ifdef ACT_BRICK_SKIP_LOOKUP
        #extension GL_ARB_shader_bit_encoding : enable
    #endif

@ 430 430 26
    const ivec3 brickGrid = voxelVolumeSize >> 3;
    const uint volumeBrickCount = uint(brickGrid.x * brickGrid.y * brickGrid.z);
    const int actLayerLightSource = 2;
    const int actLayerState = 3;
    const uint actFlagAnyLight = 1u;
    const uint actFlagAnyChange = 2u;
    const uint actFlagFaceShift = 2u;
    const uint actCheckSolidVoxels = 1u << 8u;

    ivec3 GetBrickFlagTexel(ivec3 storageBrick, int layer) {
        return storageBrick + ivec3(0, 0, layer * brickGrid.z);
    }

    // Corner i (bit 0 x, bit 1 y, bit 2 z picks hi) of the box from lo to hi
    ivec3 PickBoxCorner(ivec3 lo, ivec3 hi, int i) {
        return ivec3((i & 1) != 0 ? hi.x : lo.x, (i & 2) != 0 ? hi.y : lo.y, (i & 4) != 0 ? hi.z : lo.z);
    }

    #ifdef SHADOWCOMP
        #define OPTIMIZATION_ACT_BEHIND_PLAYER
        #define OPTIMIZATION_ACT_HALF_RATE_SPREADING
        #if defined OPTIMIZATION_ACT_BEHIND_PLAYER && !defined COLORED_LIGHT_FOG
            #define ACT_RETAIN_BEHIND_PLAYER // behind-player texels are not stored, so the old light stays
        #endif
    #endif

@ 1265 1288 3
        #ifdef SHADOW
            return all(greaterThanEqual(voxelPos, vec3(0.0))) && all(lessThan(voxelPos, vec3(voxelVolumeSize)));
        #else
@ 1425 1425 2
            voxelPos /= vec3(voxelVolumeSize);
            return clamp01(voxelPos) == voxelPos;
@ 1440 1529 0
@ 1536 1634 8
    const uint voxelMapLaneMask = 65535u;

    ivec3 GetVoxelMapTexel(ivec3 pos) {
        return ivec3(pos.x >> 1, pos.yz);
    }

    uint GetVoxelMapShift(ivec3 pos) {
        return uint(pos.x & 1) << 4u;
@ 1681 1733 1
        return (texelFetch(voxel_sampler, GetVoxelMapTexel(pos), 0).x >> GetVoxelMapShift(pos)) & voxelMapLaneMask;
@ 1740 1805 85
    uint GetVoxelVolume(ivec3 pos) {
        return GetVoxelVolumeRaw(pos) & 32767u;
    }

    #if defined SHADOW && defined VERTEX_SHADER
        uint VoxelMapAtomicUpdate(ivec3 pos, uint value, bool keepMax) {
            ivec3 texel = GetVoxelMapTexel(pos);
            uint shift = GetVoxelMapShift(pos);
            uint mask = voxelMapLaneMask << shift;
            uint old = imageLoad(voxel_img, texel).x;
            while (true) {
                uint previous = (old & mask) >> shift;
                uint updated = (old & ~mask) | ((keepMax ? max(previous, value) : value) << shift);
                uint seen = imageAtomicCompSwap(voxel_img, texel, old, updated);
                if (seen == old) return previous;
                old = seen;
            }
            return 0u;
        }

        uint VoxelMapAtomicExchange(ivec3 pos, uint value) {
            return VoxelMapAtomicUpdate(pos, value, false);
        }

        uint VoxelMapAtomicMax(ivec3 pos, uint value) {
            return VoxelMapAtomicUpdate(pos, value, true);
        }
    #endif

    #if defined ACT_TRACK_CAMERA_DELTA || (defined SHADOW && defined VERTEX_SHADER && defined ACT_BRICK_SKIP) || defined SHADOWCOMP || defined ACT_VOXEL_CLEAR
        #include "/lib/voxelization/actState.glsl"
    #endif

    ivec3 GetFloodfillCameraBlock() {
        #ifdef ACT_TRACK_CAMERA_DELTA
            return GetHistoryCameraBlock(0);
        #else
            return cameraPositionBestInt;
        #endif
    }

    ivec3 GetLightStorageOffset(ivec3 cameraBlock) {
        #if COLORED_LIGHTING_INTERNAL == 128 || COLORED_LIGHTING_INTERNAL == 256 || COLORED_LIGHTING_INTERNAL == 512 || COLORED_LIGHTING_INTERNAL == 1024
            return (cameraBlock - voxelVolumeSize / 2) & (voxelVolumeSize - 1);
        #else
            return (cameraBlock - voxelVolumeSize / 2 + voxelVolumeSize * 1048576) % voxelVolumeSize;
        #endif
    }

    ivec3 GetCurrentLightStorageOffset() {
        return GetLightStorageOffset(GetFloodfillCameraBlock());
    }

    ivec3 VoxelToLightStorage(ivec3 voxelPos, ivec3 storageOffset) {
        ivec3 storagePos = voxelPos + storageOffset;
        return storagePos - voxelVolumeSize * ivec3(greaterThanEqual(storagePos, voxelVolumeSize));
    }

    ivec3 LightStorageToVoxel(ivec3 storagePos, ivec3 storageOffset) {
        ivec3 voxelPos = storagePos - storageOffset;
        return voxelPos + voxelVolumeSize * ivec3(lessThan(voxelPos, ivec3(0)));
    }

    vec4 GetFilteredLightVolume(vec3 pos, sampler3D ff_sampler, ivec3 storageOffset) {
        vec4 lightVolume = vec4(0.0);
        const vec3 halfTexel = 0.5 / vec3(voxelVolumeSize);
        vec3 uvw = fract(clamp(pos, halfTexel, 1.0 - halfTexel) + vec3(storageOffset) / vec3(voxelVolumeSize));
        if (all(lessThanEqual(abs(uvw - 0.5), 0.5 - halfTexel))) {
            lightVolume = texture(ff_sampler, uvw);
        } else {
            vec3 seam = vec3(greaterThan(abs(uvw - 0.5), 0.5 - halfTexel));
            vec3 frac = fract(uvw * vec3(voxelVolumeSize) - 0.5);
            vec3 lastTexel = mix(uvw, 1.0 - halfTexel, seam);
            vec3 firstTexel = mix(uvw, halfTexel, seam);
            for (int i = 0; i < 8; i++) {
                vec3 side = vec3(i & 1, (i >> 1) & 1, (i >> 2) & 1);
                if (any(greaterThan(side, seam))) continue;
                vec3 w = mix(vec3(1.0), mix(1.0 - frac, frac, side), seam);
                lightVolume += w.x * w.y * w.z * textureLod(ff_sampler, mix(lastTexel, firstTexel, side), 0.0);
            }
        }
        return lightVolume;
    }

    vec4 GetComplexLightVolume(vec3 pos, sampler3D ff_sampler, int flagLayer) {
@ 1844 1965 2
        #ifndef ACT_CORNER_LEAK_FIX_ALL_PASSES
            #if defined COMPOSITE1 || defined DEFERRED1 || (defined COMPOSITE && WORLD_SPACE_REFLECTIONS_INTERNAL <= 0)
@ 2043 2043 2
        ivec3 storageOffset = GetCurrentLightStorageOffset();

@ 2079 2131 18
            // Hardware filtering at the stored position.
            // Within half a texel of the storage wrap the filter would need texels from both ends, so we'd have it done by hand there.
            vec3 voxelPos = clamp(pos * vec3(voxelVolumeSize), vec3(0.5), vec3(voxelVolumeSize) - 0.5);
            vec3 storagePos = voxelPos + vec3(storageOffset);
            storagePos -= vec3(voxelVolumeSize) * vec3(greaterThanEqual(storagePos, vec3(voxelVolumeSize)));
            if (all(greaterThanEqual(storagePos, vec3(0.5))) && all(lessThanEqual(storagePos, vec3(voxelVolumeSize) - 0.5))) {
                lightVolume = texture(ff_sampler, storagePos / vec3(voxelVolumeSize));
            } else {
                vec3 texPos = storagePos - 0.5;
                ivec3 base = ivec3(floor(texPos));
                vec3 frac = texPos - vec3(base);
                for (int z = 0; z <= 1; z++) for (int y = 0; y <= 1; y++) for (int x = 0; x <= 1; x++) {
                    ivec3 texel = base + ivec3(x, y, z);
                    texel += voxelVolumeSize * (ivec3(lessThan(texel, ivec3(0))) - ivec3(greaterThanEqual(texel, voxelVolumeSize)));
                    vec3 w = mix(1.0 - frac, frac, vec3(x, y, z));
                    lightVolume += w.x * w.y * w.z * texelFetch(ff_sampler, texel, 0);
                }
            }
@ 2474 2474 10
            #ifdef ACT_BRICK_SKIP_LOOKUP
                ivec3 brickLo = VoxelToLightStorage(clamp(base, ivec3(0), voxelVolumeSize - 1), storageOffset) >> 3;
                ivec3 brickHi = VoxelToLightStorage(clamp(base + 1, ivec3(0), voxelVolumeSize - 1), storageOffset) >> 3;
                uint brickFlags = 0u;
                for (int i = 0; i < 8; i++)
                    brickFlags |= texelFetch(actBrick_sampler, GetBrickFlagTexel(PickBoxCorner(brickLo, brickHi, i), flagLayer), 0).r;
                if ((brickFlags & actFlagAnyLight) == 0u) return vec4(0.0);
                bool checkVoxels = (brickFlags & actCheckSolidVoxels) != 0u;
            #endif

@ 3930 4036 6
                        vec4 cornerLight = texelFetch(ff_sampler, VoxelToLightStorage(p, storageOffset), 0);
                        #ifdef ACT_BRICK_SKIP_LOOKUP
                            if (checkVoxels ? GetVoxelVolume(p) == 1u : floatBitsToUint(cornerLight.r) == 0x80000000u) continue;
                        #else
                            if (GetVoxelVolume(p) == 1u) continue;
                        #endif
@ 4102 4180 1
                        lightVolume += weight * cornerLight;
@ 4506 4584 1
            lightVolume = GetComplexLightVolume(pos, floodfill_sampler_copy, 1);
@ 4601 4674 1
            lightVolume = GetComplexLightVolume(pos, floodfill_sampler, 0);
@ 5664 5664 1
    #if defined SHADOW && defined VERTEX_SHADER
@ 5770 5847 1
        "lightVoxelization.glsl", "specialBlocklightColors.glsl", "item.properties"
@ 25220 25220 16
    #endif

    #if defined SHADOW && defined VERTEX_SHADER && defined ACT_BRICK_SKIP
        // Light sources mark their brick so the floodfill never skips a brick that holds one
        void MarkLightSourceBrick(ivec3 storagePos) {
            ivec3 storageBrick = storagePos >> 3;
            imageStore(actBrick_img, GetBrickFlagTexel(storageBrick, actLayerLightSource), uvec4(1u));
        }

        // imageAtomicMax into voxels that terrain may also write, so the final value can differ between frames for the same scene
        void MarkNonDeterministicLightSource(ivec3 voxelPos) {
            ivec3 storagePos = VoxelToLightStorage(voxelPos, GetCurrentLightStorageOffset());
            MarkLightSourceBrick(storagePos);
            MarkConflictingBrick(storagePos);
        }
    #endif
@ 27111 27111 12
                #ifdef ACT_BRICK_SKIP
                    ivec3 storagePos = VoxelToLightStorage(ivec3(voxelPos), GetCurrentLightStorageOffset());
                    if (uint(voxelData - 2) < 198u) MarkLightSourceBrick(storagePos);

                    // ACT stops recomputing settled bricks, which would freeze animated light colors
                    #if END_ROD_COLOR_PROFILE == 2 || (END_ROD_COLOR_PROFILE == 3 && defined OVERWORLD)
                        if (voxelData == 3) MarkConflictingBrick(storagePos); // End Rod
                    #endif
                    #ifdef PURPLE_END_FIRE_INTERNAL
                        if (voxelData == 5 || voxelData == 15) MarkConflictingBrick(storagePos); // Fire, Campfire
                    #endif
                #endif
@ 27328 27414 7
                #ifdef ACT_BRICK_SKIP
                    uint previous = VoxelMapAtomicExchange(ivec3(voxelPos), uint(voxelData));
                    if (previous == 0u) HashVoxelWrite(storagePos, uint(voxelData));
                    else if (previous != uint(voxelData)) MarkConflictingBrick(storagePos);
                #else
                    VoxelMapAtomicExchange(ivec3(voxelPos), uint(voxelData));
                #endif
