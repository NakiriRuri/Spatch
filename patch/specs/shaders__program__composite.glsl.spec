# shaders/program/composite.glsl
@ 465 514 16
#ifdef WSR_ATLAS_BAKE
    vec2 texCoord = vec2(0.0);
    vec3 sunVec = GetSunVector();
#elif defined WSR_TRACE_PREPASS
    vec2 texCoord;
    vec3 sunVec = GetSunVector();
    layout(local_size_x = 4, local_size_y = 8) in;
    const vec2 workGroupsRender = vec2(WSR_REFLECTION_SCALE, WSR_REFLECTION_SCALE);
#else
    #ifdef WSR_SPLIT_ENABLED
        vec2 texCoord;
    #else
        noperspective in vec2 texCoord;
    #endif
    in vec3 sunVec;
#endif
@ 526 554 5
    #if defined WSR_TRACE_PREPASS || defined WSR_ATLAS_BAKE
        float vlFactor = 0.0;
    #else
        flat in float vlFactor;
    #endif
@ 585 627 1
const bool colortex9MipmapEnabled = true;
@ 1688 1688 3
#ifdef TAA
    #include "/lib/antialiasing/jitter.glsl"
#endif
@ 2389 2389 3
#ifdef WSR_ATLAS_BAKE
    #include "/program/bake_reflection_lighting.glsl"
#else
@ 2403 2450 16
    #ifdef WSR_SPLIT_ENABLED
        ivec2 wsrSize = GetReflectionBufferSize();
        vec2 wsrPixelScale = view / vec2(wsrSize);
        vec2 reflectionView = vec2(wsrSize);
        vec2 reflectionFragCoord = gl_FragCoord.xy * wsrPixelScale;
        #ifdef WSR_TRACE_PREPASS
            if (any(greaterThanEqual(ivec2(gl_GlobalInvocationID.xy), wsrSize))) return;
            hitBuffer.hits[GetReflectionPixelIndex()].ids = uvec4(0u);
        #endif
        texCoord = gl_FragCoord.xy / vec2(wsrSize);
        ivec2 texelCoord = ivec2(gl_FragCoord.xy * wsrPixelScale);
    #else
        vec2 reflectionView = view;
        vec2 reflectionFragCoord = gl_FragCoord.xy;
        ivec2 texelCoord = ivec2(texCoord * view);
    #endif
@ 2663 2663 13
    vec3 wsrNormalGradX = vec3(0.0), wsrNormalGradY = vec3(0.0);
    #if WORLD_SPACE_REFLECTIONS_INTERNAL > 0 && WATER_REFLECT_QUALITY >= 1
        #ifndef WSR_TRACE_PREPASS
            #ifdef WSR_SPLIT_ENABLED
                float wsrPixelStep = wsrPixelScale.x;
            #else
                float wsrPixelStep = dFdx(texCoord.x) * viewWidth;
            #endif
            wsrNormalGradX = GetWSRNormalGrad(dFdx(texture4.rgb), wsrPixelStep);
            wsrNormalGradY = GetWSRNormalGrad(dFdy(texture4.rgb), wsrPixelStep);
        #endif
    #endif

@ 3047 3234 6
        WSR_PRECISE vec3 normalM = mat3(gbufferModelView) * texture4.rgb;
        vec4 screenPos = vec4((vec2(texelCoord) + 0.5) / view, z0, 1.0);
        #ifdef TAA
            if (texture4.a >= 0.0) screenPos.xy = TAAJitter(screenPos.xy, -0.5);
        #endif
        WSR_PRECISE vec4 viewPos = gbufferProjectionInverse * (screenPos * 2.0 - 1.0);
@ 3264 3406 3
        float lViewPos = length(viewPos.xyz);
        WSR_PRECISE vec3 nViewPos = normalize(viewPos.xyz);
        WSR_PRECISE vec3 playerPos = ViewToPlayer(viewPos.xyz);
@ 3450 3529 1
        WSR_PRECISE float dither = texture2DLod(noisetex, reflectionFragCoord / 128.0, 0.0).b;
@ 3849 3886 1
        float fresnelM = abs(texture4.a);
@ 4506 4506 18
            #ifdef WSR_TRACE_PREPASS
                #if WATER_REFLECT_QUALITY >= 1
                    if (z0 != z1) {
                        ivec2 p = ivec2(gl_GlobalInvocationID.xy), quad = p & ~ivec2(1);
                        ivec2 px0 = ivec2((vec2(quad.x, p.y) + 0.5) * wsrPixelScale);
                        ivec2 px1 = ivec2((vec2(min(quad.x + 1, wsrSize.x - 1), p.y) + 0.5) * wsrPixelScale);
                        ivec2 py0 = ivec2((vec2(p.x, quad.y) + 0.5) * wsrPixelScale);
                        ivec2 py1 = ivec2((vec2(p.x, min(quad.y + 1, wsrSize.y - 1)) + 0.5) * wsrPixelScale);
                        float wsrPixelStep = wsrPixelScale.x;
                        wsrNormalGradX = GetWSRNormalGrad(
                            texelFetch(colortex4, px1, 0).rgb - texelFetch(colortex4, px0, 0).rgb, wsrPixelStep
                        );
                        wsrNormalGradY = GetWSRNormalGrad(
                            texelFetch(colortex4, py1, 0).rgb - texelFetch(colortex4, py0, 0).rgb, wsrPixelStep
                        );
                    }
                #endif
            #endif
@ 5271 5362 2
            vec2 roughCoord = reflectionFragCoord / 128.0;
            WSR_PRECISE vec3 roughNoise = vec3(
@ 5745 5796 1
            WSR_PRECISE vec3 refNormal = normalM + roughNoise;
@ 5797 5901 1
            float enderDragonDead = 1.0 - texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
@ 6093 6218 1
                                            smoothnessDM, normalM, vec3(0.0), vec3(0.0), 0.0, enderDragonDead, vec2(0.0), wsrNormalGradX, wsrNormalGradY);
@ 7716 7770 1
                        virtualPrevRefPos.xy *= reflectionView;
@ 8015 8049 1
                        ) / reflectionView;
@ 8111 8188 1
                        vec2 pixelMovement = reflectionView * (prevPos.xy - texCoord);
@ 8915 9001 1
                            - 0.03 * length(reflectionView * (virtualPrevRefPos.xy - texCoord))
@ 9440 9555 1
                        reflectOutput.rgb = BlendReflectionHistory(reflectOutput.rgb, prevRef, min1(minBlendFactor / prevValid));
@ 9707 9743 3
    #ifndef WSR_TRACE_PREPASS
        gl_FragData[0] = SanitizeReflection(reflectOutput);
    #endif
@ 9900 9950 3
        #ifndef WSR_TRACE_PREPASS
            gl_FragData[1] = vec4(texture4.rgb, 1.0);
        #endif
@ 9972 9972 2
#endif

@ 10074 10107 3
#ifndef WSR_SPLIT_ENABLED
    noperspective out vec2 texCoord;
#endif
@ 10307 10368 3
    #ifndef WSR_SPLIT_ENABLED
        texCoord = (gl_TextureMatrix[0] * gl_MultiTexCoord0).xy;
    #endif
@ 10414 10495 1
        vlFactor = texelFetch(colortex5, ivec2(viewWidth-1, viewHeight-1), 0).r;
