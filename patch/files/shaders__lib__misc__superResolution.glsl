/*
    NOTE - HARD RULE FOR THIS FILE AND EVERYTHING IT IS INCLUDED INTO:
    never write a double quote character inside a comment. Voxy expands this source into a
    JSON string for its patch data and only escapes quotes that sit in line comments, so a
    quote in a block comment truncates the JSON and the whole shader pack fails to load with
    Failed to parse patch data gson. This has already cost two debugging rounds.

    Super Resolution mod integration (schema v3, see /superresolution.v3.json)

    The mod never changes the resolution the game renders at, it only plugs an upscaler
    into the composite chain. Providing a lower render resolution is entirely up to us,
    so the scene is rendered into the lower-left corner of the regular, full sized
    buffers and everything up to the trigger point works inside that corner:

        buffer coord = srRenderScale * screen coord

    Once SR has run (right before composite4) colortex0 holds the upscaled image at the
    full screen resolution, so every later pass goes back to plain screen coordinates.
    Buffers that are still at the render resolution - most importantly the depth
    buffers, the material mask and the normal buffer - have to be sampled through
    SRToRenderCoord() / SRToRenderTexel() from that point on.
*/

/*
    SR_SHOULD_APPLY_SCALE rather than SR_ENABLE gates the scaling: in Frame Generation
    Only mode SR is active and still reads our colour, depth and motion vectors, but it
    performs no upscaling and expects the scene at the native resolution.
*/
#if SR_SHOULD_APPLY_SCALE
    /*
        The Voxy programs must not declare these: Voxy already declares every uniform that
        program/voxy.json lists (including these three, which its Super Resolution aware
        preprocessor types for us), and a second declaration is a hard GLSL error:
        declaration conflicts with previous declaration.

        NOTE for this whole file: never put a double quote character in a comment here.
        Voxy embeds this source in a JSON string and only escapes backslashes, so a quote
        silently terminates the string and the whole shader pack fails to load.
    */
    #ifndef VOXY_PATCH
        uniform vec2 SRScaledViewportSize;
        uniform vec2 SROriginalViewportSize;
    #endif

    // Taken from the mod instead of recomputed from SR_RENDER_SCALE_FACTOR so that the
    // corner we render into matches the region SR reads exactly, including the rounding
    // the mod applies and any window resize that happens without a shader reload.
    vec2 srRenderScale = SRScaledViewportSize / SROriginalViewportSize;
    vec2 srUpscaleRatio = SROriginalViewportSize / SRScaledViewportSize;

    // Largest coordinate that still contains scene data. Sampling past this reads
    // whatever the unused part of the buffer happens to hold.
    vec2 srScreenEdge = SRScaledViewportSize / SROriginalViewportSize;
#else
    const vec2 srRenderScale = vec2(1.0);
    const vec2 srUpscaleRatio = vec2(1.0);
    const vec2 srScreenEdge = vec2(1.0);
#endif

/*
    Rendering into a smaller corner makes the screen space derivatives behind mipmap
    selection larger by exactly the upscale ratio, so the hardware picks a coarser mip
    than it would at native and the frame stays soft after upscaling. Biasing the lookup
    back by log2(render scale) hands the upscaler the detail it is supposed to resolve.
*/
#if SR_SHOULD_APPLY_SCALE
    float srMipBias = log2(SR_RENDER_SCALE_FACTOR);
#else
    float srMipBias = 0.0;
#endif

// Buffer coordinate -> screen coordinate, for anything that gets unprojected.
vec2 SRExpandCoord(vec2 coord) {
    #if SR_SHOULD_APPLY_SCALE
        return coord * srUpscaleRatio;
    #else
        return coord;
    #endif
}

// Screen coordinate -> buffer coordinate, for anything that comes out of a projection.
vec2 SRShrinkCoord(vec2 coord) {
    #if SR_SHOULD_APPLY_SCALE
        return coord * srRenderScale;
    #else
        return coord;
    #endif
}

// Same as SRShrinkCoord() but in NDC, where the corner mapping picks up an offset.
vec2 SRShrinkNDC(vec2 ndc) {
    #if SR_SHOULD_APPLY_SCALE
        return ndc * srRenderScale + srRenderScale - 1.0;
    #else
        return ndc;
    #endif
}

// Keeps a sample inside the rendered corner. Used where an offset could walk out of it,
// which would otherwise read whatever the unused part of the buffer holds.
vec2 SRClampCoord(vec2 coord) {
    #if SR_SHOULD_APPLY_SCALE
        return clamp(coord, 0.5 / SROriginalViewportSize, srScreenEdge - 0.5 / SROriginalViewportSize);
    #else
        vec2 halfTexel = 0.5 / vec2(viewWidth, viewHeight);
        return clamp(coord, halfTexel, 1.0 - halfTexel);
    #endif
}

// For passes that run after SR and therefore work at the screen resolution, but still
// need to read a buffer that was written at the render resolution (depth in particular).
vec2 SRToRenderCoord(vec2 coord) {
    #if SR_SHOULD_APPLY_SCALE
        return coord * srRenderScale;
    #else
        return coord;
    #endif
}

ivec2 SRToRenderTexel(ivec2 texel) {
    #if SR_SHOULD_APPLY_SCALE
        return ivec2(vec2(texel) * srRenderScale);
    #else
        return texel;
    #endif
}

// Clip space transform that moves the scene into the rendered corner. Applied on top of
// whatever projection the program already used, so it works for gbufferProjection,
// dhProjection and vxProj alike.
vec4 SRScaleClipPos(vec4 pos) {
    #if SR_SHOULD_APPLY_SCALE
        pos.xy = pos.xy * srRenderScale + (srRenderScale - 1.0) * pos.w;
    #endif
    return pos;
}

/*
    Size of the region that is actually rasterised, in pixels. This has to be derived from
    srRenderScale - the very same value SRScaleClipPos uses to squeeze the scene into the
    corner - so that it always describes where the geometry really lands. SRScaledViewportSize
    and SR_RENDER_SCALE_FACTOR can disagree (the mod reports a 1:1 viewport while the macro
    still carries the requested ratio, or vice versa), and using either one directly made the
    state texel sit next to the rendered region instead of inside it.
*/
vec2 SRRenderSize() {
    #if SR_SHOULD_APPLY_SCALE
        return vec2(viewWidth, viewHeight) * srRenderScale;
    #else
        return vec2(viewWidth, viewHeight);
    #endif
}

/*
    A couple of passes carry state between frames in one dedicated pixel of a buffer
    (vlFactor, used by the scene aware light shafts). That pixel must be a pixel that really
    gets rasterised, otherwise the state is never written and the feature silently keeps its
    initial value.

    The stock code uses the top-right pixel of the screen, which works because a full screen
    quad covers it. In the corner the right and top edges land exactly on pixel grid lines
    (2580 * 2/3 = 1720.0), and OpenGL does not fill pixels on the right/bottom edge of a
    primitive, so that pixel is never drawn. Park the state at an interior pixel instead -
    pixel (1, 1) is always inside the rendered corner and never on an edge.
*/
ivec2 SRStateTexel() {
    #if SR_SHOULD_APPLY_SCALE
        return ivec2(1, 1);
    #else
        return ivec2(viewWidth, viewHeight) - 1;
    #endif
}

bool SRIsStateTexel(vec2 fragCoord) {
    #if SR_SHOULD_APPLY_SCALE
        return all(lessThan(abs(fragCoord - vec2(1.5)), vec2(1.0)));
    #else
        vec2 size = vec2(viewWidth, viewHeight);
        return size.x + size.y - fragCoord.x - fragCoord.y < 1.5;
    #endif
}
