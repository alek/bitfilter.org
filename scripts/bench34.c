// Laptop measurements for article 2.02: pointer-chase latency by working-set size,
// cost of a trivial system call, pipe ping-pong between two processes, memcpy bandwidth.
// cc -O2 -o /tmp/bench34 scripts/bench34.c && ./bench34   (prints JSON, ~30 s)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <unistd.h>

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static uint64_t rs = 88172645463325252ull;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }

static double chase(size_t bytes) {
    size_t n = bytes / 64;                 // one pointer per 64-byte line
    char *buf = aligned_alloc(4096, n * 64);
    size_t *perm = malloc(n * sizeof(size_t));
    for (size_t i = 0; i < n; i++) perm[i] = i;
    for (size_t i = n - 1; i > 0; i--) { size_t j = rnd() % (i + 1); size_t t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    for (size_t i = 0; i < n; i++) *(void **)(buf + perm[i] * 64) = buf + perm[(i + 1) % n] * 64;
    void **p = (void **)(buf + perm[0] * 64);
    size_t steps = 20000000;
    for (size_t i = 0; i < n; i++) p = (void **)*p;   // warm
    double t0 = now();
    for (size_t i = 0; i < steps; i++) p = (void **)*p;
    double t = now() - t0;
    if (p == 0) printf("x");
    free(perm); free(buf);
    return t / steps * 1e9;
}

int main(void) {
    printf("{\"chase\":[");
    size_t sizes[] = {16<<10, 64<<10, 256<<10, 1<<20, 4<<20, 16<<20, 64<<20, 256<<20, 1024u<<20};
    for (int i = 0; i < 9; i++) printf("%s[%zu,%.2f]", i ? "," : "", sizes[i], chase(sizes[i]));
    printf("],");
    // trivial system call (getppid is not cached by libc on macOS)
    int N = 2000000; volatile long s = 0; double t0 = now();
    for (int i = 0; i < N; i++) s += getppid();
    printf("\"syscall_ns\":%.1f,", (now() - t0) / N * 1e9);
    // pipe ping-pong: one byte each way between parent and child
    int a[2], b[2]; pipe(a); pipe(b); char c = 0; int R = 100000;
    if (fork() == 0) { for (int i = 0; i < R; i++) { read(a[0], &c, 1); write(b[1], &c, 1); } _exit(0); }
    t0 = now();
    for (int i = 0; i < R; i++) { write(a[1], &c, 1); read(b[0], &c, 1); }
    printf("\"pipe_rtt_us\":%.2f,", (now() - t0) / R * 1e6);
    // memcpy bandwidth, 256 MiB
    size_t M = 256u << 20; char *x = malloc(M), *y = malloc(M); memset(x, 1, M); memset(y, 2, M);
    t0 = now(); for (int i = 0; i < 8; i++) memcpy(y, x, M);
    double tm = now() - t0; long z = 0; for (size_t i = 0; i < M; i += 4096) z += y[i];
    printf("\"memcpy_gbs\":%.1f,\"check\":%ld}\n", 8.0 * M / tm / 1e9, z);
    return 0;
}
