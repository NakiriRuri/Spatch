# shaders/lib/antialiasing/taa.glsl
@ 5229 5296 1
        float cloudLinearDepth = texture2D(colortex5, texCoord).r;
@ 7402 7495 1
    if (tempColor == vec3(0.0) || any(isnan(tempColor)) || any(isinf(tempColor))) { // Fixes the first frame and invalid history
