# shaders/lib/materials/materialMethods/reflectionBackground.glsl
@ 335 335 159
#if defined OVERWORLD && defined WSR_SKY_OBJECTS && (defined COMPOSITE || defined GBUFFERS_WATER)
    #define REFLECT_SUN_MOON
    #include "/lib/atmospherics/sunMoonShading.glsl"

    #if SUN_MOON_STYLE == 1
        #include "/lib/voxelization/SSBOs/celestialQuadBuffer.glsl"

        vec3 GetReflectedSunMoon(vec3 nViewPosR, float RVdotU, float RVdotS) {
            if (abs(RVdotS) < 0.85) return vec3(0.0);

            int body = RVdotS > 0.0 ? 0 : 1;
            if (celestialQuads.frames[body] != frameCounter) return vec3(0.0);

            int first = body * 4;
            vec3 origin = celestialQuads.corners[first].xyz;
            vec3 edgeU = celestialQuads.corners[first + 1].xyz - origin;
            vec3 edgeV = celestialQuads.corners[first + 2].xyz - origin;
            vec3 quadNormal = cross(edgeU, edgeV);
            float rayDist = dot(origin, quadNormal) / dot(nViewPosR, quadNormal);
            if (!(rayDist > 0.0)) return vec3(0.0);

            vec3 offset = nViewPosR * rayDist - origin;
            float uu = dot(edgeU, edgeU), uv = dot(edgeU, edgeV), vv = dot(edgeV, edgeV);
            float pu = dot(offset, edgeU), pv = dot(offset, edgeV);
            vec2 quadPos = vec2(vv * pu - uv * pv, uu * pv - uv * pu) / (uu * vv - uv * uv);
            if (any(lessThan(quadPos, vec2(0.0))) || any(greaterThan(quadPos, vec2(1.0)))) return vec3(0.0);

            vec2 texCoord0 = celestialQuads.texCoords[first];
            vec2 texCoordR = texCoord0 + quadPos.x * (celestialQuads.texCoords[first + 1] - texCoord0)
                                       + quadPos.y * (celestialQuads.texCoords[first + 2] - texCoord0);

            vec4 color;
            if (body == 0) {
                ivec2 texSize = textureSize(celestialSunTex, 0);
                color = texelFetch(celestialSunTex, clamp(ivec2(texCoordR * vec2(texSize)), ivec2(0), texSize - 1), 0);
            } else {
                ivec2 texSize = textureSize(celestialMoonTex, 0);
                color = texelFetch(celestialMoonTex, clamp(ivec2(texCoordR * vec2(texSize)), ivec2(0), texSize - 1), 0);
            }
            color.rgb *= celestialQuads.colors[body].rgb;

            ShadeSunMoon(color.rgb, body == 0, body == 1, RVdotU);
            FadeSkyTextured(color);

            return color.rgb * color.a;
        }
    #else
        #include "/lib/shaderSettings/tonemaps.glsl"
        #include "/lib/atmospherics/stars.glsl"

        bool IsACESSunTint() {
            const int DoCompTonemap = 0;
            const int DoBSLTonemap = 1;
            const int ACESTonemap = 2;
            const int ACESRedModified = 3;
            const int BurgessTonemap = 4;
            const int LottesTonemap = 5;
            const int Uncharted2 = 6;
            const int uncharted2_tonemap_partial = 7;
            const int uncharted2_filmic = 8;
            const int reinhard2 = 9;
            const int filmic = 10;
            const int GTTonemap = 11;
            const int uchimura = 12;
            const int agxTonemap = 13;
            const int unreal = 14;
            const int doSimpleTonemap = 15;
            return tonemap == ACESTonemap;
        }

        vec4 GetProceduralReflectedSunMoon(vec3 nViewPosR, float RVdotU, float RVdotS) {
            float absVdotS = abs(RVdotS);
            #if SUN_MOON_STYLE == 2
                float sunSizeFactor1 = 0.9975;
                float sunSizeFactor2 = 400.0;
                float moonCrescentOffset = 0.0055;
                float moonPhaseFactor1 = 2.45;
                float moonPhaseFactor2 = 750.0;
            #else
                float sunSizeFactor1 = 0.9983;
                float sunSizeFactor2 = 588.235;
                float moonCrescentOffset = 0.0042;
                float moonPhaseFactor1 = 2.2;
                float moonPhaseFactor2 = 1000.0;
            #endif
            #ifdef MODDED_MARS_SUNSET
                const float marsSunSize = 0.55;
                sunSizeFactor1 = 1.0 - (1.0 - sunSizeFactor1) * pow2(marsSunSize);
                sunSizeFactor2 /= pow2(marsSunSize);
            #endif
            if (absVdotS > sunSizeFactor1) {
                float sunMoonMixer = sqrt1(sunSizeFactor2 * (absVdotS - sunSizeFactor1));

                #ifdef SUN_MOON_DURING_RAIN
                    sunMoonMixer *= 1.0 - 0.4 * rainFactor2;
                #else
                    sunMoonMixer *= 1.0 - rainFactor2;
                #endif

                if (RVdotS > 0.0) {
                    sunMoonMixer = pow2(sunMoonMixer) * GetHorizonFactor(SdotU);
                    #ifdef CAVE_FOG
                        sunMoonMixer *= 1.0 - 0.65 * GetCaveFactor();
                    #endif
                    float sunBrightness = 25.0;
                    vec3 sunDiscColor = IsACESSunTint() ? vec3(1.0, 0.698, 0.5451) : vec3(0.9, 0.5, 0.3);
                    #ifdef MODDED_MARS_SUNSET
                        sunDiscColor = mix(sunDiscColor, MARS_SUNSET_SUN_COLOR * 0.5, invNoonFactor2);
                    #endif
                    return vec4(sunDiscColor * sunBrightness, sunMoonMixer);
                }
                #if !(defined MODDED_MOON_DEFINE || defined MODDED_MARS_SUNSET)
                else {
                    float horizonFactor = GetHorizonFactor(-SdotU);
                    sunMoonMixer = max0(sunMoonMixer - 0.25) * 1.33333 * horizonFactor;

                    vec2 starCoord = GetStarCoordUpperHemisphere(nViewPosR, 1.0) * 0.5 + 0.617;
                    float moonNoise = texture2DLod(noisetex, starCoord, 0.0).g
                                    + texture2DLod(noisetex, starCoord * 2.5, 0.0).g * 0.7
                                    + texture2DLod(noisetex, starCoord * 5.0, 0.0).g * 0.5;
                    moonNoise = max0(moonNoise - 0.75) * 1.7;
                    vec3 moonColor = vec3(0.38, 0.4, 0.5);
                    #if BLOOD_MOON > 0
                        moonColor = mix(moonColor, vec3(0.4588, 0.149, 0.149) * 1.5, getBloodMoon(sunVisibility));
                    #endif
                    moonColor *= (1.2 - (0.2 + 0.2 * sqrt1(nightFactor)) * moonNoise);

                    if (moonPhase >= 1) {
                        float moonPhaseOffset = 0.0;
                        if (moonPhase != 4) {
                            moonPhaseOffset = moonCrescentOffset;
                            moonColor *= 8.5;
                        } else moonColor *= 10.0;
                        if (moonPhase > 4) {
                            moonPhaseOffset = -moonPhaseOffset;
                        }

                        float ang = fract(timeAngle - (0.25 + moonPhaseOffset));
                        ang = (ang + (cos(ang * 3.14159265358979) * -0.5 + 0.5 - ang) / 3.0) * 6.28318530717959;
                        vec2 sunRotationData2 = vec2(cos(sunPathRotation * 0.01745329251994), -sin(sunPathRotation * 0.01745329251994));
                        vec3 rawSunVec2 = (gbufferModelView * vec4(vec3(-sin(ang), cos(ang) * sunRotationData2) * 2000.0, 1.0)).xyz;

                        float moonPhaseVdosS = dot(nViewPosR, normalize(rawSunVec2.xyz));
                        sunMoonMixer *= pow2(1.0 - min1(pow(abs(moonPhaseVdosS), moonPhaseFactor2) * moonPhaseFactor1));
                    } else moonColor *= 4.0;

                    #ifdef CAVE_FOG
                        sunMoonMixer *= 1.0 - 0.5 * GetCaveFactor();
                    #endif

                    return vec4(moonColor, sunMoonMixer);
                }
                #endif
            }
            return vec4(0.0);
        }
    #endif
#endif

@ 3935 3935 9
        #ifdef REFLECT_SUN_MOON
            #if SUN_MOON_STYLE == 1
                skyReflection += GetReflectedSunMoon(nViewPosR, RVdotU, RVdotS);
            #else
                vec4 reflectedSunMoon = GetProceduralReflectedSunMoon(nViewPosR, RVdotU, RVdotS);
                skyReflection = mix(skyReflection, reflectedSunMoon.rgb, reflectedSunMoon.a);
            #endif
        #endif

@ 4263 4391 1
                float specularHighlight = GGX(normalM, nViewPos, lightVec, max(dot(normalM, lightVec), 0.0), smoothness, 0.05, normalM);
@ 5224 5320 1
                float vlFactorM = texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
@ 5363 5455 1
                float vlFactorM = texelFetch(gaux2, ivec2(viewWidth-1, viewHeight-1), 0).r;
@ 8109 8515 7
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined GBUFFERS_WATER
        reflectionBackgroundContribution = skyReflection * (1.0 - reflection.a);
    #endif
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && defined COMPOSITE
        reflection.rgb += skyReflection * (1.0 - reflection.a);
    #else
        reflection.rgb = mix(skyReflection, reflection.rgb, reflection.a);
@ 8526 8598 0
