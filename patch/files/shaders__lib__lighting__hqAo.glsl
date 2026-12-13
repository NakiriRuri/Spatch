#if !defined HQ_AO_FILE
#define HQ_AO_FILE

// HQ AO (screenshot mode)
// ------------------------
// Ground-truth-ambient-occlusion style horizon based AO. It only runs while the player
// stands still with the GUI hidden - the situation in which a screenshot is taken - and
// accumulates over several frames, so the per frame sample budget can stay small while the
// converged image is far cleaner than the always-on screen space AO. Normal gameplay keeps
// using the original SSAO path, so nothing changes visually or in terms of cost while moving.
//
// Ambient occlusion algorithm based on Photon Shaders by SixthSurge (Benjamin Stott).
// The Photon Shaders License Agreement permits studying the source and redistributing
// modified portions of it; the license text is bundled as PHOTON_LICENSE.txt in the pack
// root. The formulas below follow the published GTAO paper as implemented by Photon; the
// code itself is an adaptation written for this pack's pipeline, screen space buffers and
// accumulation scheme.
//
// The converged result is accumulated in colortex16 (r = AO, g = normalized sample count,
// b = encoded view depth) and consumed by deferred1.
//
// [Dev9Migration] SR-aware port: depthtex1 stays in pack screen space while HQ AO
// reconstructs full-screen positions, so clamp/shrink/expand through the SR helpers.

#if HQ_AO

// HQ AO accumulation buffer (r: AO, g: count, b: depth code). Declared explicitly: the pack
// only ships sampler declarations up to colortex15/20 in uniforms.glsl.
uniform sampler2D colortex16;

// [N2] SR helpers fallback: without active Super Resolution the SR coordinate helpers are not
// compiled. Under frame-generation-only they are identity, so aliases are enough.
#if !defined SR_ENABLE || !SR_ENABLE
    #define SRExpandCoord(c) (c)
    #define SRShrinkCoord(c) (c)
    #define SRClampCoord(c) (c)
#endif

const float HQ_PI = 3.14159265;
const float HQ_HALF_PI = 1.57079633;

vec3 HQ_Unproject(vec2 uv, float depth) {
    vec4 v = gbufferProjectionInverse * vec4(vec3(uv, depth) * 2.0 - 1.0, 1.0);
    return v.xyz / v.w;
}

vec2 HQ_Project(vec3 viewPos) {
    vec4 c = gbufferProjection * vec4(viewPos, 1.0);
    return (c.xy / max(abs(c.w), 1e-6)) * 0.5 + 0.5;
}

// View space geometric normal rebuilt from depth derivatives. This avoids depending on a
// stored G-buffer normal, which the pack only has while Photonics is active.
vec3 HQ_GeometryNormal(vec3 viewPosC) {
    vec3 n = normalize(cross(dFdx(viewPosC), dFdy(viewPosC)));
    if (dot(n, -viewPosC) < 0.0) n = -n;
    return n;
}

float HQ_FastAcos(float x) {
    const float C0 = 1.57018;
    const float C1 = -0.201877;
    const float C2 = 0.0464619;
    float res = (C2 * abs(x) + C1) * abs(x) + C0;
    res *= sqrt(1.0 - abs(x));
    return x >= 0.0 ? res : HQ_PI - res;
}

// Analytic integral of the visible arc between the two horizon angles of a slice.
float HQ_IntegrateArc(vec2 h, float n, float cosN) {
    vec2 tmp = cosN + 2.0 * h * sin(n) - cos(2.0 * h - n);
    return 0.25 * (tmp.x + tmp.y);
}

// Largest horizon angle along one screen space direction.
// The angle is measured against the view direction, which is what makes the surface slope
// (gamma) correction below meaningful.
float HQ_MaxHorizonAngle(vec3 viewSliceDir, vec3 viewerDir, vec3 screenPos, vec3 viewPos, float radius, float dither) {
    float stepSize = radius / float(HQ_AO_STEPS);
    float maxCosTheta = -1.0;

    vec2 rayStep = HQ_Project(viewPos + viewSliceDir * stepSize) - screenPos.xy;
    float rayStepLen = max(length(rayStep), 1e-8);
    vec2 pixelSize = 1.0 / vec2(viewWidth, viewHeight);
    vec2 rayPos = screenPos.xy + rayStep * (dither + maxOf(pixelSize) / rayStepLen);

    for (int i = 0; i < HQ_AO_STEPS; ++i, rayPos += rayStep) {
        vec2 clampedPos = clamp(rayPos, 0.0, 1.0);
        // depthtex1 holds opaque depth only, so translucent leaves and water never act as
        // occluders for the terrain behind them
        float depth = texture2D(depthtex1, SRClampCoord(SRShrinkCoord(clampedPos))).r;

        if (depth >= 0.9999999) continue;              // sky
        if (depth < 0.56) continue;                    // hand / entities, same guard as SSAO
        if (abs(depth - screenPos.z) < 1e-6) continue; // the surface being shaded

        vec3 offset = HQ_Unproject(clampedPos, depth) - viewPos;
        float lenSq = dot(offset, offset);
        if (lenSq < 1e-10) continue;

        float norm = inversesqrt(lenSq);
        // Fade towards the search radius instead of cutting the contribution off
        float distanceFalloff = clamp((sqrt(lenSq) - 0.75 * radius) / (0.25 * radius), 0.0, 1.0);

        float cosTheta = dot(viewerDir, offset) * norm;
        cosTheta = mix(cosTheta, -1.0, distanceFalloff);

        maxCosTheta = max(cosTheta, maxCosTheta);
    }

    return HQ_FastAcos(clamp(maxCosTheta, -1.0, 1.0));
}

// Rotated slices around the view axis. Each slice is traced to both sides and integrated
// analytically. The gamma term is the slope of the surface inside the slice plane: only the
// part of the horizon that rises above it is allowed to occlude, which keeps large flat
// surfaces from darkening themselves.
float HQ_GTAO(vec3 viewPosC, vec3 viewNormal, float centerDepth, vec2 dither) {
    float ao = 0.0;

    vec3 viewerDir = normalize(-viewPosC);
    vec3 viewerRight = normalize(cross(vec3(0.0, 1.0, 0.0), viewerDir));
    vec3 viewerUp = cross(viewerDir, viewerRight);
    mat3 localToView = mat3(viewerRight, viewerUp, viewerDir);

    // Close range gaps are where screen space AO shows its worst artifacts, so shrink the
    // radius a little bit near the camera
    float radiusScale = clamp(0.5 + 0.5 * smoothstep(0.0, 81.0, dot(viewPosC, viewPosC)), 0.5, 1.0);
    float radius = HQ_AO_RADIUS * radiusScale;

    vec3 screenPos = vec3(SRExpandCoord(texCoord), centerDepth);

    for (int i = 0; i < HQ_AO_SLICES; ++i) {
        float sliceAngle = (float(i) + dither.x) * (HQ_PI / float(HQ_AO_SLICES));

        vec3 sliceDir = vec3(cos(sliceAngle), sin(sliceAngle), 0.0);
        vec3 viewSliceDir = localToView * sliceDir;

        // Surface slope inside this slice, measured against the view direction
        vec3 orthoDir = sliceDir - dot(sliceDir, viewerDir) * viewerDir;
        vec3 axis = cross(sliceDir, viewerDir);
        vec3 projectedNormal = viewNormal - axis * dot(viewNormal, axis);

        float normalLenSq = max(dot(projectedNormal, projectedNormal), 1e-8);
        float normalNorm = inversesqrt(normalLenSq);

        float sgnGamma = sign(dot(orthoDir, projectedNormal));
        float cosGamma = clamp(dot(projectedNormal, viewerDir) * normalNorm, 0.0, 1.0);
        float gamma = sgnGamma * HQ_FastAcos(cosGamma);

        vec2 maxHorizon;
        maxHorizon.x = HQ_MaxHorizonAngle(-viewSliceDir, viewerDir, screenPos, viewPosC, radius, dither.y);
        maxHorizon.y = HQ_MaxHorizonAngle( viewSliceDir, viewerDir, screenPos, viewPosC, radius, dither.y);

        // Only the part of the horizon above the surface slope occludes
        maxHorizon = gamma + clamp(vec2(-1.0, 1.0) * maxHorizon - gamma, -HQ_HALF_PI, HQ_HALF_PI);

        ao += HQ_IntegrateArc(maxHorizon, gamma, cosGamma) * normalLenSq * normalNorm;
    }

    ao /= float(HQ_AO_SLICES);

    // Multi-bounce approximation: fully occluded ambient is never completely black
    const float surroundingsAlbedo = 0.2;
    ao /= surroundingsAlbedo * ao + (1.0 - surroundingsAlbedo);

    return clamp(ao, 0.0, 1.0);
}

// Weighted fetch of the previous accumulation for the 3x3 spatial resolve.
// Returns (r * w, g * w, w) so the caller can normalise.
vec3 HQ_AccumSample(ivec2 offsetPx, float depthCode) {
    vec4 s = texelFetch(colortex16, texelCoord + offsetPx, 0);
    float w = 1.0 - clamp((abs(s.b - depthCode) - 0.004) / 0.016, 0.0, 1.0);
    return vec3(s.r, s.g, 1.0) * w;
}

vec4 HQ_AO_Accumulate(vec3 viewPosC, float lViewPos, float centerDepth, float rawDither) {
    float depthCode = HQ_DepthCode(lViewPos);

    // Spatial resolve over a 3x3 neighbourhood, gated by depth so silhouettes do not bleed
    vec3 acc = HQ_AccumSample(ivec2( 1,  0), depthCode)
             + HQ_AccumSample(ivec2(-1,  0), depthCode)
             + HQ_AccumSample(ivec2( 0,  1), depthCode)
             + HQ_AccumSample(ivec2( 0, -1), depthCode)
             + HQ_AccumSample(ivec2( 1,  1), depthCode)
             + HQ_AccumSample(ivec2(-1,  1), depthCode)
             + HQ_AccumSample(ivec2( 1, -1), depthCode)
             + HQ_AccumSample(ivec2(-1, -1), depthCode);

    vec4 centre = texelFetch(colortex16, texelCoord, 0);
    acc += vec3(centre.r, centre.g, 1.0);

    vec2 prev = acc.z > 0.001 ? vec2(acc.x, acc.y) / acc.z : vec2(1.0, 0.0);
    float prevCount = prev.g * float(HQ_AO_CONVERGE_FRAMES);

    vec3 normal = HQ_GeometryNormal(viewPosC);
    float frameSeed = fract(rawDither + float(frameCounter) * 0.61803398);
    vec2 dither = vec2(frameSeed, fract(frameSeed * 7.0 + 0.37));
    float aoNow = HQ_GTAO(viewPosC, normal, centerDepth, dither);

    // colortex16 is never cleared, so the first read (or a stale counter) is discarded
    bool valid = prevCount >= 0.5 && prevCount <= float(HQ_AO_CONVERGE_FRAMES) + 1.0 && prev.r > 0.0 && prev.r <= 1.0;
    // History rejection for geometry that moved while the camera stood still
    valid = valid && abs(centre.b - depthCode) < HQ_DEPTH_TOLERANCE;
    valid = valid && !(abs(aoNow - prev.r) > 0.45 && prevCount > 8.0);

    float count = valid ? min(prevCount + 1.0, float(HQ_AO_CONVERGE_FRAMES)) : 1.0;
    float blend = 1.0 / count;
    float ao = valid ? mix(prev.r, aoNow, blend) : aoNow;

    return vec4(ao, count / float(HQ_AO_CONVERGE_FRAMES), depthCode, 1.0);
}

#endif // HQ_AO

#endif // HQ_AO_FILE
