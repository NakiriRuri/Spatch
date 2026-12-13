// Motion vectors for the Super Resolution mod, full SR scaling path.
// Vectors are previous_uv minus current_uv in the render target's own UV space.
// The mod cancels jitter itself, so take it back out before reprojecting.

#ifndef MOTION_VECTORS_FILE
#define MOTION_VECTORS_FILE

#include "/lib/antialiasing/jitter.glsl"
#include "/lib/misc/reprojection.glsl"

#if defined DISTANT_HORIZONS || defined VOXY
    vec2 ReprojectionLod(vec3 pos, mat4 projectionInverse, mat4 previousProjection) {
        pos = pos * 2.0 - 1.0;

        vec4 viewPosPrev = projectionInverse * vec4(pos, 1.0);
        viewPosPrev /= viewPosPrev.w;
        viewPosPrev = gbufferModelViewInverse * viewPosPrev;

        vec4 previousPosition = viewPosPrev + vec4(cameraPosition - previousCameraPosition, 0.0);
        previousPosition = gbufferPreviousModelView * previousPosition;
        previousPosition = previousProjection * previousPosition;
        return previousPosition.xy / previousPosition.w * 0.5 + 0.5;
    }
#endif

vec2 GetMotionVector(vec2 coord, ivec2 texel) {
    // Buffer coordinate -> un-jittered screen coordinate.
    vec2 curCoord = SRExpandCoord(TAAJitter(coord, -0.5));

    float z0 = texelFetch(depthtex0, texel, 0).r;

    // The hand is locked to the camera and does not move on screen. Reprojecting it would
    // smear it around, which is why the pack's own temporal pass skips it too (z <= 0.56).
    if (z0 <= 0.56) return vec2(0.0);

    vec2 prvCoord = Reprojection(vec3(curCoord, z0), cameraPosition - previousCameraPosition);

    #if defined DISTANT_HORIZONS || defined VOXY
        // Beyond the vanilla far plane the depth is 1.0 and the LOD mod owns the surface,
        // so its own matrices have to do the reprojection.
        if (z0 == 1.0) {
            #ifdef VOXY
                float vxDepth = texelFetch(vxDepthTexTrans, texel, 0).r;
                if (vxDepth < 1.0) {
                    prvCoord = ReprojectionLod(vec3(curCoord, vxDepth), vxProjInv, vxProjPrev);
                }
            #elif defined DISTANT_HORIZONS
                float dhDepth = texelFetch(dhDepthTex, texel, 0).r;
                if (dhDepth < 1.0) {
                    prvCoord = ReprojectionLod(vec3(curCoord, dhDepth), dhProjectionInverse, dhPreviousProjection);
                }
            #endif
        }
    #endif

    if (!all(greaterThanEqual(prvCoord, vec2(0.0))) || !all(lessThanEqual(prvCoord, vec2(1.0)))) {
        return vec2(0.0);
    }

    return prvCoord - curCoord;
}

#endif
