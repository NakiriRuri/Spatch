#ifndef XEGTAO_FILE
#define XEGTAO_FILE

// Real-time horizon-based ambient occlusion (GTAO), fragment-only.
// The geometric normal is rebuilt from depthtex1 neighbours instead of
// screen-space derivatives, so it stays valid inside the per-pixel depth branch.
#if (XEGTAO > 0 || XEGTAO_DEBUG == 2) && SSAO_QUALI > 0
float XeGTAO_Compute(float z0) {
    float th = 1.0 / gbufferProjection[1][1];
    vec4 c0 = vec4(texCoord * 2.0 - 1.0, z0 * 2.0 - 1.0, 1.0);
    vec4 p0 = gbufferProjectionInverse * c0;
    vec3 xePos = p0.xyz / p0.w;

    ivec2 xeMaxTexel = ivec2(vec2(viewWidth, viewHeight)) - 1;
    ivec2 xeTC = clamp(texelCoord, ivec2(0), xeMaxTexel);
    ivec2 xeTCL = clamp(xeTC - ivec2(1, 0), ivec2(0), xeMaxTexel);
    ivec2 xeTCR = clamp(xeTC + ivec2(1, 0), ivec2(0), xeMaxTexel);
    ivec2 xeTCD = clamp(xeTC - ivec2(0, 1), ivec2(0), xeMaxTexel);
    ivec2 xeTCU = clamp(xeTC + ivec2(0, 1), ivec2(0), xeMaxTexel);
    vec2 xeInvView = 1.0 / vec2(viewWidth, viewHeight);
    float xeZL = texelFetch(depthtex1, xeTCL, 0).r;
    float xeZR = texelFetch(depthtex1, xeTCR, 0).r;
    float xeZD = texelFetch(depthtex1, xeTCD, 0).r;
    float xeZU = texelFetch(depthtex1, xeTCU, 0).r;
    vec2 xeUvL = (vec2(xeTCL) + 0.5) * xeInvView;
    vec2 xeUvR = (vec2(xeTCR) + 0.5) * xeInvView;
    vec2 xeUvD = (vec2(xeTCD) + 0.5) * xeInvView;
    vec2 xeUvU = (vec2(xeTCU) + 0.5) * xeInvView;
    vec4 xePL4 = gbufferProjectionInverse * vec4(xeUvL * 2.0 - 1.0, xeZL * 2.0 - 1.0, 1.0);
    vec4 xePR4 = gbufferProjectionInverse * vec4(xeUvR * 2.0 - 1.0, xeZR * 2.0 - 1.0, 1.0);
    vec4 xePD4 = gbufferProjectionInverse * vec4(xeUvD * 2.0 - 1.0, xeZD * 2.0 - 1.0, 1.0);
    vec4 xePU4 = gbufferProjectionInverse * vec4(xeUvU * 2.0 - 1.0, xeZU * 2.0 - 1.0, 1.0);
    vec3 xePL = (xeZL > 0.56 && xeZL < 0.9999) ? xePL4.xyz / xePL4.w : xePos;
    vec3 xePR = (xeZR > 0.56 && xeZR < 0.9999) ? xePR4.xyz / xePR4.w : xePos;
    vec3 xePD = (xeZD > 0.56 && xeZD < 0.9999) ? xePD4.xyz / xePD4.w : xePos;
    vec3 xePU = (xeZU > 0.56 && xeZU < 0.9999) ? xePU4.xyz / xePU4.w : xePos;
    vec3 xeN = cross(xePR - xePL, xePU - xePD);
    float xeNLen = length(xeN);
    if (xeNLen < 1e-8) {
        xeN = normalize(-xePos);
    } else {
        xeN /= xeNLen;
        if (dot(xeN, -xePos) < 0.0) xeN = -xeN;
    }

    float xeAo = 1.0;
    // No camera-distance gate: AO is evaluated for every visible world pixel, like the stock SSAO.
    float xeOcc = 0.0;
    float xeIgn = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))));
    for (int d = 0; d < XEGTAO_DIRS; d++) {
        float phi = (float(d) + xeIgn) * (6.2831853 / float(XEGTAO_DIRS));
        vec2 dd = vec2(cos(phi), sin(phi));
        float h = 0.0;
        for (int i = 1; i <= XEGTAO_STEPS; i++) {
            float fr = float(i) / float(XEGTAO_STEPS);
            float rm = XEGTAO_RADIUS * fr * fr;
            vec2 suv = texCoord + dd * rm / (2.0 * abs(xePos.z) * th);
            if (suv.x < 0.0 || suv.x > 1.0 || suv.y < 0.0 || suv.y > 1.0) break;
            float dz = texelFetch(depthtex1, clamp(ivec2(suv * vec2(viewWidth, viewHeight)), ivec2(0), xeMaxTexel), 0).r;
            vec4 c1 = vec4(suv * 2.0 - 1.0, dz * 2.0 - 1.0, 1.0);
            vec4 p1 = gbufferProjectionInverse * c1;
            vec3 q = p1.xyz / p1.w;
            vec3 vv = q - xePos;
            float vl = length(vv);
            if (vl < 1e-4 || vl > XEGTAO_RADIUS) break;
            float cc = dot(vv / vl, xeN);
            h = max(h, max(cc, 0.0) * (1.0 - vl / XEGTAO_RADIUS));
        }
        xeOcc += h;
    }
    xeAo = clamp(1.0 - xeOcc / float(XEGTAO_DIRS) * XEGTAO_STRENGTH * 1.5, 0.0, 1.0);
    return pow(clamp01(xeAo), SSAO_I * 0.004);
}
#endif

#endif
