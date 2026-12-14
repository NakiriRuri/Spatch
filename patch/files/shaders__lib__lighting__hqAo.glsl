#if !defined HQ_AO_FILE
#define HQ_AO_FILE

// HQ AO (screenshot mode)
// -----------------------
// Original screen-space horizon ambient occlusion for still screenshots. It runs only while
// the player stands still with the GUI hidden, and accumulates over several frames in
// colortex16, so a small per-frame budget converges to a clean image. Normal gameplay keeps
// using the stock SSAO path untouched.
//
// This implementation was written for this pack. Each slice of the surface tangent plane
// traces the opaque depth buffer on both sides to find the highest occluder above the
// tangent plane. The cosine-weighted visible part of the hemisphere slice is then
//     visibility = 1 - (sin(h+) + sin(h-)) / 2
// where h is the occlusion elevation of the highest point found on that side. No G-buffer
// normal is required: the geometric normal is rebuilt from neighbouring depth samples of
// depthtex1, which also keeps this valid inside the per-pixel screenshot branch.
//
// colortex16 layout (RGBA16F): r = AO, g = normalized sample count, b = view depth code.
// Consumed by deferred1.

#if HQ_AO

uniform sampler2D colortex16;

// SR helpers are not compiled when Super Resolution is absent or FG-only (no upscale).
#if !defined SR_ENABLE || !SR_ENABLE
    #define SRExpandCoord(c) (c)
    #define SRShrinkCoord(c) (c)
    #define SRClampCoord(c) (c)
#endif

const float HQ_TWO_PI = 6.28318530718;
const float HQ_GOLDEN_ANGLE = 2.39996322973;

// Opaque depth lookup that stays inside the rendered part of depthtex1.
float HQ_DepthAt(vec2 screenCoord) {
    vec2 uv = clamp(screenCoord, 0.0, 1.0);
    return texture2D(depthtex1, SRClampCoord(SRShrinkCoord(uv))).r;
}

vec3 HQ_ViewFromUV(vec2 screenCoord, float depth) {
    vec4 v = gbufferProjectionInverse * vec4(vec3(screenCoord, depth) * 2.0 - 1.0, 1.0);
    return v.xyz / v.w;
}

vec2 HQ_Project(vec3 viewPos) {
    vec4 c = gbufferProjection * vec4(viewPos, 1.0);
    return (c.xy / max(abs(c.w), 1e-6)) * 0.5 + 0.5;
}

// View-space geometric normal from four depth neighbours. Sampling the depth buffer instead
// of using screen-space derivatives avoids undefined behaviour in the non-uniform branch
// that enables this effect.
vec3 HQ_ViewNormal(vec2 screenCoord, vec3 centerView) {
    vec2 px = 2.0 / vec2(viewWidth, viewHeight);
    vec2 uvL = clamp(screenCoord - vec2(px.x, 0.0), 0.0, 1.0);
    vec2 uvR = clamp(screenCoord + vec2(px.x, 0.0), 0.0, 1.0);
    vec2 uvD = clamp(screenCoord - vec2(0.0, px.y), 0.0, 1.0);
    vec2 uvU = clamp(screenCoord + vec2(0.0, px.y), 0.0, 1.0);

    float zL = HQ_DepthAt(uvL);
    float zR = HQ_DepthAt(uvR);
    float zD = HQ_DepthAt(uvD);
    float zU = HQ_DepthAt(uvU);

    bool okL = zL > 0.56 && zL < 0.9999;
    bool okR = zR > 0.56 && zR < 0.9999;
    bool okD = zD > 0.56 && zD < 0.9999;
    bool okU = zU > 0.56 && zU < 0.9999;

    vec3 pL = okL ? HQ_ViewFromUV(uvL, zL) : centerView;
    vec3 pR = okR ? HQ_ViewFromUV(uvR, zR) : centerView;
    vec3 pD = okD ? HQ_ViewFromUV(uvD, zD) : centerView;
    vec3 pU = okU ? HQ_ViewFromUV(uvU, zU) : centerView;

    vec3 n = cross(pR - pL, pU - pD);
    float len = length(n);
    if (len < 1e-8) {
        n = normalize(-centerView);
    } else {
        n /= len;
        if (dot(n, -centerView) < 0.0) n = -n;
    }
    return n;
}

// Stable tangent frame around the geometric normal, including for normals pointing along
// the world up axis.
mat3 HQ_TangentBasis(vec3 n) {
    vec3 helper = abs(n.y) < 0.99 ? vec3(0.0, 1.0, 0.0) : vec3(1.0, 0.0, 0.0);
    vec3 t = normalize(cross(helper, n));
    vec3 b = cross(n, t);
    return mat3(t, b, n);
}

// Highest occluder silhouette above the tangent plane along one screen ray, expressed as
// sin of the elevation angle. A small fade near the search radius hides the cut-off.
float HQ_SliceOcclusion(vec3 center, vec3 normal, vec3 side, vec2 screenCenter, vec2 rayStep, float radius, float stepJitter) {
    float sinH = 0.0;
    for (int i = 0; i < HQ_AO_STEPS; ++i) {
        float t = (float(i) + stepJitter) / float(HQ_AO_STEPS);
        vec2 uv = screenCenter + rayStep * t;
        if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) break;

        float d = HQ_DepthAt(uv);
        if (d <= 0.56 || d >= 0.9999) continue;

        vec3 q = HQ_ViewFromUV(uv, d);
        vec3 rel = q - center;
        float dist = length(rel);
        if (dist < 1e-4 || dist > radius) continue;

        float along = dot(rel, side);
        float height = dot(rel, normal);
        if (along <= 1e-4 || height <= 0.0) continue;

        float h = height * inversesqrt(height * height + along * along);
        h *= 1.0 - smoothstep(0.75, 1.0, dist / radius);
        sinH = max(sinH, h);
    }
    return sinH;
}

float HQ_ComputeAO(vec3 viewPos, vec3 normal, vec2 screenCoord, vec2 dither) {
    mat3 basis = HQ_TangentBasis(normal);
    float baseAngle = float(frameCounter) * HQ_GOLDEN_ANGLE
                    + dither.x * (HQ_TWO_PI / float(HQ_AO_SLICES));
    float accum = 0.0;

    for (int i = 0; i < HQ_AO_SLICES; ++i) {
        float phi = baseAngle + float(i) * (HQ_TWO_PI / float(HQ_AO_SLICES));
        vec3 side = basis[0] * cos(phi) + basis[1] * sin(phi);
        vec2 ray = HQ_Project(viewPos + side * HQ_AO_RADIUS) - screenCoord;
        if (dot(ray, ray) < 1e-10) continue;

        float pos = HQ_SliceOcclusion(viewPos, normal, side, screenCoord, ray, HQ_AO_RADIUS, dither.y);
        float neg = HQ_SliceOcclusion(viewPos, normal, -side, screenCoord, -ray, HQ_AO_RADIUS, dither.y);
        accum += 0.5 * (pos + neg);
    }

    return clamp(1.0 - accum / float(HQ_AO_SLICES), 0.0, 1.0);
}

vec4 HQ_AO_Accumulate(vec3 viewPosC, float lViewPos, float centerDepth, float rawDither) {
    ivec2 maxTexel = ivec2(vec2(viewWidth, viewHeight)) - 1;
    ivec2 centerTexel = clamp(texelCoord, ivec2(0), maxTexel);
    float depthCode = HQ_DepthCode(lViewPos);

    // Take only this pixel's own history: re-reading a 3x3 neighbourhood every frame
    // repeatedly diffuses the accumulation and makes the result blurrier over time.
    vec4 centre = texelFetch(colortex16, centerTexel, 0);
    vec2 prev = centre.rg;
    float prevCount = prev.g * float(HQ_AO_CONVERGE_FRAMES);

    vec2 screenCoord = SRExpandCoord(texCoord);
    vec3 normal = HQ_ViewNormal(screenCoord, viewPosC);
    float frameSeed = fract(rawDither + float(frameCounter) * 0.61803398);
    vec2 dither = vec2(frameSeed, fract(frameSeed * 7.0 + 0.37));
    float aoNow = HQ_ComputeAO(viewPosC, normal, screenCoord, dither);

    // colortex16 is never cleared, so the first read (or a stale counter) is discarded.
    bool valid = prevCount >= 0.5 && prevCount <= float(HQ_AO_CONVERGE_FRAMES) + 1.0
              && prev.r > 0.0 && prev.r <= 1.0;
    // Reject history for geometry that moved while the camera stood still.
    valid = valid && abs(centre.b - depthCode) < HQ_DEPTH_TOLERANCE;
    valid = valid && !(abs(aoNow - prev.r) > 0.45 && prevCount > 8.0);

    float count = valid ? min(prevCount + 1.0, float(HQ_AO_CONVERGE_FRAMES)) : 1.0;
    float blend = 1.0 / count;
    float ao = valid ? mix(prev.r, aoNow, blend) : aoNow;

    return vec4(ao, count / float(HQ_AO_CONVERGE_FRAMES), depthCode, 1.0);
}

#endif // HQ_AO

#endif // HQ_AO_FILE
