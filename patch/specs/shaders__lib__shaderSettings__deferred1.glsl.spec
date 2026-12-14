# shaders/lib/shaderSettings/deferred1.glsl
@ 623 623 37

// Screenshot AO: highest-quality horizon-based AO for this pack. Only runs while standing
// still with the GUI hidden and is accumulated over several frames. Off by default: normal
// gameplay keeps the original SSAO path untouched.
#define HQ_AO 0 //[0 1]
#if HQ_AO
    #define HQ_AO_SLICES 16
    #define HQ_AO_STEPS 10
    #define HQ_AO_RADIUS 6.0
    #define HQ_AO_CONVERGE_FRAMES 192
#endif

// Encoded view depth: monotonic, fine resolution up close. Used for history rejection in
// the accumulator and for validating the resulting AO.
float HQ_DepthCode(float lViewPos) {
    return lViewPos / (lViewPos + 8.0);
}
#define HQ_DEPTH_TOLERANCE 0.012

// Real-time GTAO: XeGTAO-style horizon-based AO computed in the fragment shader from depthtex1.
// The switch and the sample count live in one option, mirroring the stock SSAO quality tiers.
// Debug views are a separate option so AO can be compared against the original SSAO.
#define XEGTAO 0 //[0 1 2 3]
#define XEGTAO_RADIUS 1.6 //[0.5 0.75 1.0 1.25 1.5 1.6 1.75 2.0 2.25 2.5 2.75 3.0 3.5 4.0]
#define XEGTAO_STRENGTH 1.0 //[0.4 0.5 0.6 0.7 0.8 0.9 1.0 1.1 1.2 1.35 1.5 1.75 2.0 2.5]
#if XEGTAO == 1
    #define XEGTAO_DIRS 4
    #define XEGTAO_STEPS 3
#elif XEGTAO == 2
    #define XEGTAO_DIRS 6
    #define XEGTAO_STEPS 4
#else
    #define XEGTAO_DIRS 8
    #define XEGTAO_STEPS 6
#endif
// 0 off / 1 white + stock SSAO / 2 white + real-time GTAO / 3 white without AO / 4 white + screenshot GTAO
#define XEGTAO_DEBUG 0 //[0 1 2 3 4]
