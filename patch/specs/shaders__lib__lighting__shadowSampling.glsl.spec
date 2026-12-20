# shaders/lib/lighting/shadowSampling.glsl
@ 406 561 1
    vec3 SampleShadowColor(vec3 shadowPos, float shadow0, float shadow1, float colorMult, float colorPow) {
@ 597 711 2
        if (shadow0 < 1.0 && shadow1 * 0.9999 > shadow0) {
            shadowcol = texture2D(shadowcolor0, shadowPos.st).rgb * shadow1;
@ 712 966 2
            shadowcol *= colorMult;
            shadowcol = pow(shadowcol, vec3(colorPow));
@ 1038 1038 10
    vec3 SampleShadowRest(vec3 shadowPos, float shadow0, float colorMult, float colorPow) {
        float shadow1 = 0.0;
        if (shadow0 < 1.0) shadow1 = shadow2D(shadowtex1, vec3(shadowPos.st, shadowPos.z)).x;
        return SampleShadowColor(shadowPos, shadow0, shadow1, colorMult, colorPow);
    }

    vec3 SampleShadow(vec3 shadowPos, float colorMult, float colorPow) {
        return SampleShadowRest(shadowPos, shadow2D(shadowtex0, shadowPos).x, colorMult, colorPow);
    }

@ 2028 2506 25
        // Four depth fetches go out before any dependent work so their latency overlaps.
        // shadowSamples is always even.
        for (int i = 0; i < shadowSamples; i += 2) {
            vec2 offsetA = offsetDist(gradientNoise + i, shadowSamples) * offset;
            vec2 offsetB = offsetDist(gradientNoise + (i + 1), shadowSamples) * offset;
            float zA = shadowPos.z, zB = shadowPos.z;
            if (leaves) {
                zA = shadowPos.z - 0.12 * offset * (gradientNoise + i) / shadowSamples;
                zB = shadowPos.z - 0.12 * offset * (gradientNoise + (i + 1)) / shadowSamples;
            }
            vec3 p0 = vec3(shadowPos.st + offsetA, zA);
            vec3 p1 = vec3(shadowPos.st - offsetA, zA);
            vec3 p2 = vec3(shadowPos.st + offsetB, zB);
            vec3 p3 = vec3(shadowPos.st - offsetB, zB);
            float s0 = shadow2D(shadowtex0, p0).x;
            float s1 = shadow2D(shadowtex0, p1).x;
            float s2 = shadow2D(shadowtex0, p2).x;
            float s3 = shadow2D(shadowtex0, p3).x;
            vec4 t = vec4(0.0);
            if (min(min(s0, s1), min(s2, s3)) < 1.0)
                t = vec4(shadow2D(shadowtex1, p0).x, shadow2D(shadowtex1, p1).x, shadow2D(shadowtex1, p2).x, shadow2D(shadowtex1, p3).x);
            shadow += SampleShadowColor(p0, s0, t.x, colorMult, colorPow);
            shadow += SampleShadowColor(p1, s1, t.y, colorMult, colorPow);
            shadow += SampleShadowColor(p2, s2, t.z, colorMult, colorPow);
            shadow += SampleShadowColor(p3, s3, t.w, colorMult, colorPow);
