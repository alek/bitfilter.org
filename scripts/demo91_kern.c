// Matrix multiplication kernels for article 7.06 (scripts/demo91.py builds this into a shared library in the
// git-ignored scripts/demo91_cache and calls it through ctypes). Single-threaded, float32, row-major, C += A*B.
//   mm_ijk      the textbook triple loop: the inner loop walks a column of B with stride n
//   mm_ikj      the same arithmetic with the loops interchanged: every inner loop is unit-stride and vectorizes
//   mm_blocked  ikj inside 64 x 256 x 256 cache blocks
//   mm_packed   blocked, B panel packed contiguously, 8 x 16 register micro-kernel (the Goto/BLIS structure)
#include <string.h>
#include <stdlib.h>

void mm_ijk(int n, const float *A, const float *B, float *C) {
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            float s = C[i * n + j];
            for (int k = 0; k < n; k++) s += A[i * n + k] * B[k * n + j];
            C[i * n + j] = s;
        }
}

void mm_ikj(int n, const float *A, const float *B, float *C) {
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++) {
            float a = A[i * n + k];
            const float *b = B + k * n; float *c = C + i * n;
            for (int j = 0; j < n; j++) c[j] += a * b[j];
        }
}

#define MB 64
#define KB 256
#define NB 256
void mm_blocked(int n, const float *A, const float *B, float *C) {
    for (int i0 = 0; i0 < n; i0 += MB)
        for (int k0 = 0; k0 < n; k0 += KB)
            for (int j0 = 0; j0 < n; j0 += NB) {
                int i1 = i0 + MB < n ? i0 + MB : n, k1 = k0 + KB < n ? k0 + KB : n, j1 = j0 + NB < n ? j0 + NB : n;
                for (int i = i0; i < i1; i++)
                    for (int k = k0; k < k1; k++) {
                        float a = A[i * n + k];
                        const float *b = B + k * n; float *c = C + i * n;
                        for (int j = j0; j < j1; j++) c[j] += a * b[j];
                    }
            }
}

// Packed version: for each KC x NC panel of B, copy it into a contiguous buffer laid out as NC/16 slivers of
// KC x 16; for each MR = 8 rows of A, the micro-kernel keeps an 8 x 16 block of C in registers (8 x 16 floats =
// 32 NEON registers' worth; the compiler maps the accumulator array onto vector registers) and streams k.
#define MR 8
#define NR 16
#define KC 256
#define NC 512
static void micro(int kc, const float *a, int lda, const float *bp, float *c, int ldc) {
    float acc[MR][NR];
    for (int r = 0; r < MR; r++) for (int s = 0; s < NR; s++) acc[r][s] = c[r * ldc + s];
    for (int k = 0; k < kc; k++) {
        const float *b = bp + k * NR;
        for (int r = 0; r < MR; r++) {
            float ar = a[r * lda + k];
            for (int s = 0; s < NR; s++) acc[r][s] += ar * b[s];
        }
    }
    for (int r = 0; r < MR; r++) for (int s = 0; s < NR; s++) c[r * ldc + s] = acc[r][s];
}
void mm_packed(int n, const float *A, const float *B, float *C) {
    // requires n to be a multiple of 16 and 8 (the driver only calls it so)
    float *bp = aligned_alloc(64, sizeof(float) * KC * NC);
    for (int j0 = 0; j0 < n; j0 += NC) {
        int nc = j0 + NC < n ? NC : n - j0;
        for (int k0 = 0; k0 < n; k0 += KC) {
            int kc = k0 + KC < n ? KC : n - k0;
            for (int jj = 0; jj < nc; jj += NR)
                for (int k = 0; k < kc; k++)
                    memcpy(bp + jj * kc + k * NR, B + (k0 + k) * n + j0 + jj, NR * sizeof(float));
            for (int i = 0; i < n; i += MR)
                for (int jj = 0; jj < nc; jj += NR)
                    micro(kc, A + i * n + k0, n, bp + jj * kc, C + i * n + j0 + jj, n);
        }
    }
    free(bp);
}
