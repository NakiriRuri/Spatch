# shaders/lib/antialiasing/jitter.glsl
@ 269 307 1
vec2 TAAJitter(vec2 coord, float w, int frameIndex) {
@ 330 419 1
        vec2 offset = jitterOffsets[frameIndex] * (w / vec2(viewWidth, viewHeight));
@ 625 625 4

vec2 TAAJitter(vec2 coord, float w) {
    return TAAJitter(coord, w, int(framemod8));
}
