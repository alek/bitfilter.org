// CPU experiments for article 0.25: memory bandwidth and matrix-vector kernels at four weight precisions.
// Build: clang -O3 -ffast-math -mcpu=native -o cpu25bench cpu25bench.c -lpthread
// Prints JSON. Weight matrix R x C; one decode step of a dense layer is one matrix-vector product.
#include <arm_neon.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
enum { B = 32 }; // quantization block, as in llama.cpp Q8_0 / Q4_0
static int R, C, T;
static float *W32, *X, *Y, *XS, *W8S, *W4S;
static __fp16 *W16;
static int8_t *W8, *XQ;
static uint8_t *W4;
static float *BUF; static size_t BUFN;
typedef struct { int id; int kind; double out; } job;

static void *bw_worker(void *p) {
  job *j = p; size_t n = (BUFN / T) & ~(size_t)15, a = j->id * n;
  float32x4_t s0 = vdupq_n_f32(0), s1 = s0, s2 = s0, s3 = s0;
  for (size_t i = a; i < a + n; i += 16) {
    s0 = vaddq_f32(s0, vld1q_f32(BUF + i)); s1 = vaddq_f32(s1, vld1q_f32(BUF + i + 4));
    s2 = vaddq_f32(s2, vld1q_f32(BUF + i + 8)); s3 = vaddq_f32(s3, vld1q_f32(BUF + i + 12));
  }
  j->out = vaddvq_f32(vaddq_f32(vaddq_f32(s0, s1), vaddq_f32(s2, s3)));
  return 0;
}

static void gemv_rows(int kind, int r0, int r1) {
  for (int r = r0; r < r1; r++) {
    if (kind == 0) { // fp32
      const float *w = W32 + (size_t)r * C;
      float32x4_t a0 = vdupq_n_f32(0), a1 = a0, a2 = a0, a3 = a0;
      for (int c = 0; c < C; c += 16) {
        a0 = vfmaq_f32(a0, vld1q_f32(w + c), vld1q_f32(X + c)); a1 = vfmaq_f32(a1, vld1q_f32(w + c + 4), vld1q_f32(X + c + 4));
        a2 = vfmaq_f32(a2, vld1q_f32(w + c + 8), vld1q_f32(X + c + 8)); a3 = vfmaq_f32(a3, vld1q_f32(w + c + 12), vld1q_f32(X + c + 12));
      }
      Y[r] = vaddvq_f32(vaddq_f32(vaddq_f32(a0, a1), vaddq_f32(a2, a3)));
    } else if (kind == 1) { // fp16 weights, fp32 accumulate
      const __fp16 *w = W16 + (size_t)r * C;
      float32x4_t a0 = vdupq_n_f32(0), a1 = a0, a2 = a0, a3 = a0;
      for (int c = 0; c < C; c += 16) {
        float16x8_t h0 = vld1q_f16(w + c), h1 = vld1q_f16(w + c + 8);
        a0 = vfmaq_f32(a0, vcvt_f32_f16(vget_low_f16(h0)), vld1q_f32(X + c)); a1 = vfmaq_f32(a1, vcvt_high_f32_f16(h0), vld1q_f32(X + c + 4));
        a2 = vfmaq_f32(a2, vcvt_f32_f16(vget_low_f16(h1)), vld1q_f32(X + c + 8)); a3 = vfmaq_f32(a3, vcvt_high_f32_f16(h1), vld1q_f32(X + c + 12));
      }
      Y[r] = vaddvq_f32(vaddq_f32(vaddq_f32(a0, a1), vaddq_f32(a2, a3)));
    } else if (kind == 2) { // int8 weights x int8 activations, per-block scales, SDOT
      const int8_t *w = W8 + (size_t)r * C; const float *ws = W8S + (size_t)r * (C / B);
      float acc = 0;
      for (int b = 0; b < C / B; b++) {
        int32x4_t s = vdupq_n_s32(0);
        s = vdotq_s32(s, vld1q_s8(w + b * B), vld1q_s8(XQ + b * B));
        s = vdotq_s32(s, vld1q_s8(w + b * B + 16), vld1q_s8(XQ + b * B + 16));
        acc += (float)vaddvq_s32(s) * ws[b] * XS[b];
      }
      Y[r] = acc;
    } else { // int4 weights (two per byte, offset 8) x int8 activations, SDOT
      const uint8_t *w = W4 + (size_t)r * (C / 2); const float *ws = W4S + (size_t)r * (C / B);
      const uint8x16_t m = vdupq_n_u8(0x0F); const int8x16_t eight = vdupq_n_s8(8);
      float acc = 0;
      for (int b = 0; b < C / B; b++) {
        uint8x16_t v = vld1q_u8(w + b * 16);
        int8x16_t lo = vsubq_s8(vreinterpretq_s8_u8(vandq_u8(v, m)), eight);
        int8x16_t hi = vsubq_s8(vreinterpretq_s8_u8(vshrq_n_u8(v, 4)), eight);
        int32x4_t s = vdupq_n_s32(0);
        s = vdotq_s32(s, lo, vld1q_s8(XQ + b * B));
        s = vdotq_s32(s, hi, vld1q_s8(XQ + b * B + 16));
        acc += (float)vaddvq_s32(s) * ws[b] * XS[b];
      }
      Y[r] = acc;
    }
  }
}
static void *gemv_worker(void *p) { job *j = p; int n = R / T; gemv_rows(j->kind, j->id * n, j->id == T - 1 ? R : (j->id + 1) * n); return 0; }

static double run(void *(*f)(void *), int kind) {
  pthread_t th[64]; job js[64];
  double t0 = now();
  for (int i = 0; i < T; i++) { js[i] = (job){i, kind, 0}; pthread_create(&th[i], 0, f, &js[i]); }
  for (int i = 0; i < T; i++) pthread_join(th[i], 0);
  return now() - t0;
}
static double best(void *(*f)(void *), int kind, int reps) { double b = 1e9; for (int i = 0; i < reps; i++) { double t = run(f, kind); if (t < b) b = t; } return b; }
static float frand(void) { return (float)((double)rand() / RAND_MAX * 2 - 1); }

int main(void) {
  // Bandwidth: read 1 GiB with 1..10 threads.
  BUFN = (size_t)1 << 28; BUF = malloc(BUFN * 4); for (size_t i = 0; i < BUFN; i++) BUF[i] = 1e-3f * (i & 1023);
  int threads[] = {1, 2, 4, 6, 8, 10};
  printf("{\"bandwidth\":[");
  for (int k = 0; k < 6; k++) { T = threads[k]; double t = best(bw_worker, 0, 5); printf("%s{\"threads\":%d,\"GBps\":%.1f}", k ? "," : "", T, (double)((BUFN / T) & ~(size_t)15) * T * 4 / t / 1e9); fflush(stdout); }
  printf("],");
  free(BUF);

  // Matrix-vector: 16384 x 8192 weights (134M parameters: 512 MB in fp32, 64 MB in int4).
  R = 16384; C = 8192;
  size_t N = (size_t)R * C; srand(25);
  W32 = malloc(N * 4); W16 = malloc(N * 2); W8 = malloc(N); W4 = malloc(N / 2);
  W8S = malloc(N / B * 4); W4S = malloc(N / B * 4); X = malloc(C * 4); XQ = malloc(C); XS = malloc(C / B * 4); Y = malloc(R * 4);
  for (size_t i = 0; i < N; i++) W32[i] = frand() * 0.02f;
  for (int c = 0; c < C; c++) X[c] = frand();
  for (size_t i = 0; i < N; i++) W16[i] = (__fp16)W32[i];
  for (size_t b = 0; b < N / B; b++) { // per-block absmax quantization, as Q8_0 / Q4_0
    float m = 0; for (int i = 0; i < B; i++) m = fmaxf(m, fabsf(W32[b * B + i]));
    float s8 = m / 127, s4 = m / 7; W8S[b] = s8; W4S[b] = s4;
    for (int i = 0; i < B; i++) W8[b * B + i] = (int8_t)lrintf(W32[b * B + i] / (s8 ? s8 : 1));
    for (int i = 0; i < 16; i++) {
      int lo = (int)lrintf(W32[b * B + i] / (s4 ? s4 : 1)) + 8, hi = (int)lrintf(W32[b * B + 16 + i] / (s4 ? s4 : 1)) + 8;
      lo = lo < 0 ? 0 : lo > 15 ? 15 : lo; hi = hi < 0 ? 0 : hi > 15 ? 15 : hi;
      W4[b * 16 + i] = (uint8_t)(lo | (hi << 4));
    }
  }
  for (int b = 0; b < C / B; b++) { float m = 0; for (int i = 0; i < B; i++) m = fmaxf(m, fabsf(X[b * B + i])); XS[b] = m / 127; for (int i = 0; i < B; i++) XQ[b * B + i] = (int8_t)lrintf(X[b * B + i] / XS[b]); }
  // Reference in double, for error.
  double *ref = malloc(R * 8);
  for (int r = 0; r < R; r++) { double s = 0; for (int c = 0; c < C; c++) s += (double)W32[(size_t)r * C + c] * X[c]; ref[r] = s; }
  const char *names[] = {"fp32", "fp16", "int8", "int4"};
  double bytes[] = {N * 4.0, N * 2.0, N * 1.0 + N / B * 4.0, N * 0.5 + N / B * 4.0};
  printf("\"gemv\":{\"rows\":%d,\"cols\":%d,\"results\":[", R, C);
  int first = 1;
  for (int kind = 0; kind < 4; kind++) for (int k = 0; k < 6; k++) {
    T = threads[k];
    double t = best(gemv_worker, kind, 7);
    double num = 0, den = 0; for (int r = 0; r < R; r++) { num += (Y[r] - ref[r]) * (Y[r] - ref[r]); den += ref[r] * ref[r]; }
    printf("%s{\"format\":\"%s\",\"threads\":%d,\"ms\":%.3f,\"GBps\":%.1f,\"GFLOPs\":%.1f,\"rel_err\":%.2e,\"MB\":%.0f}", first ? "" : ",", names[kind], T, t * 1e3, bytes[kind] / t / 1e9, 2.0 * N / t / 1e9, sqrt(num / den), bytes[kind] / 1e6);
    first = 0; fflush(stdout);
  }
  printf("]}}\n");
  return 0;
}
