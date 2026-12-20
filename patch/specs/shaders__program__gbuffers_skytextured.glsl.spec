# shaders/program/gbuffers_skytextured.glsl
@ 1429 1498 2
#ifdef OVERWORLD
    #include "/lib/atmospherics/sunMoonShading.glsl"
@ 5217 5657 23
                #if SUN_MOON_IPBR == 3 && !defined DIMENSION_SPACE && BLOOD_MOON == 0
                    // wsr-fixes shared sun/moon shading: identical to the dev3 default path
                    ShadeSunMoon(color.rgb, isSun, isMoon, VdotU);
                    if (isSun && tonemap == ACESTonemap) {
                        // dev3 uses a warmer ACES sun tint; correct the wsr default sun tint to the dev3 result
                        color.rgb *= 0.5 * mix(vec3(1.0, 0.6275, 0.4549) * 1.2, vec3(0.35), rainFactor * 0.75) / mix(vec3(1.1, 0.55, 0.0), vec3(0.35), rainFactor * 0.75);
                    }
                #else
                    #if SUN_MOON_IPBR == 1 || SUN_MOON_IPBR == 3
                    if (isSun) {
                        #ifdef DIMENSION_SPACE
                            color.rgb = vec3(pow(dot(color.rgb, color.rgb) * 0.46, 2.0));
                            vec3 sunDiscColor = vec3(1.0, 0.698, 0.2471);
                            #ifdef MODDED_MARS_SUNSET
                                sunDiscColor = mix(sunDiscColor, MARS_SUNSET_SUN_COLOR, invNoonFactor2);
                            #endif
                            color.rgb *= sunDiscColor * 3.5 * sunVisibility2 * max(0.15, pow4(color.a));
                        #else
                            float sunBrightness = 4.5;
                            color.rgb = vec3(pow(dot(color.rgb, color.rgb) * 0.45, 6.0 - 5.0 * rainFactor));
                            if (tonemap == ACESTonemap) color.rgb *= mix(vec3(1.0, 0.6275, 0.4549) * 1.2, vec3(0.35), rainFactor * 0.75) * sunBrightness * 0.5;
                            else color.rgb *= mix(vec3(1.1, 0.55, 0.0), vec3(0.35), rainFactor * 0.75) * sunBrightness; // all other tonemaps
                            color.rgb *= 0.25 + 0.75 * sunVisibility2 + 0.5 * noonFactor;
@ 5688 6351 1
                    }
@ 6378 6419 0
@ 6420 6759 5
                    #if SUN_MOON_IPBR == 2 || SUN_MOON_IPBR == 3
                    if (isMoon) {
                        // vec3 pixelGlareColor = color.rgb;
                        // pixelGlareColor = mix(pixelGlareColor, pixelGlareColor * vec3(0.9, 0.95, 1.1), 0.5) * 1.3;
                        color.rgb *= smoothstep1(min1(length(color.rgb))) * 1.3;
@ 6760 7025 4
                        #if BLOOD_MOON > 0
                            float luminance = GetLuminance(colorP.rgb);
                            color.rgb = mix(color.rgb,  pow1_5(luminance) * vec3(0.702, 0.0, 0.0) * 1.7, getBloodMoon(sunVisibility));
                        #endif
@ 7026 7227 4
                        // float pixelGlareFactor = 1 - step(0.09,luminance);
                        // color.rgb = mix(color.rgb, pixelGlareColor, pixelGlareFactor);
                    }
                    #endif
@ 7228 7282 1
                    color.rgb *= GetHorizonFactor(VdotU);
@ 7283 7378 3
                    #ifdef CAVE_FOG
                        color.rgb *= 1.0 - 0.75 * GetCaveFactor();
                    #endif
@ 7990 8040 5
        #if !defined EUPHORIA_PATCHES_IS_SKYBOX_MOD_INSTALLED && !defined NO_RAIN_ABOVE_CLOUDS
            // wsr-fixes shared fade: here rainFactorDynamic == rainFactor, so this matches the dev3 formula
            FadeSkyTextured(color);
        #else
            if (isEyeInWater == 1) color.rgb *= 0.25;
@ 8041 8263 7
            // Reduced visibility in rain
            #ifndef EUPHORIA_PATCHES_IS_SKYBOX_MOD_INSTALLED
                float rainFactorM = rainFactorDynamic;
                #ifdef SUN_MOON_DURING_RAIN
                    rainFactorM *= 0.8;
                #endif
                color.a *= 1.0 - rainFactorM;
@ 8282 8324 0
@ 11781 11781 21
#if defined OVERWORLD && defined WSR_SKY_OBJECTS && SUN_MOON_STYLE == 1
    #define CELESTIAL_BUFFER_QUALIFIER
    #include "/lib/voxelization/SSBOs/celestialQuadBuffer.glsl"

    void StoreSunMoonCorner() {
        vec3 viewPos = (gl_ModelViewMatrix * gl_Vertex).xyz;
        vec3 nViewPos = normalize(viewPos);
        float VdotS = dot(nViewPos, sunVec);
        if (abs(VdotS) < 0.85) return;

        int body = VdotS > 0.0 ? 0 : 1;
        vec3 orbitNormal = mat3(gbufferModelView) * vec3(0.0, -SUN_ROTATION_DATA.y, SUN_ROTATION_DATA.x);
        vec3 orbitTangent = cross(sunVec, orbitNormal);
        int corner = body * 4 + int(dot(nViewPos, orbitTangent) > 0.0) + 2 * int(dot(nViewPos, orbitNormal) > 0.0);

        celestialQuads.corners[corner] = vec4(viewPos, 1.0);
        celestialQuads.texCoords[corner] = texCoord;
        celestialQuads.colors[body] = gl_Color;
        celestialQuads.frames[body] = frameCounter;
    }
#endif
@ 12255 12255 4

        #if defined WSR_SKY_OBJECTS && SUN_MOON_STYLE == 1
            StoreSunMoonCorner();
        #endif
