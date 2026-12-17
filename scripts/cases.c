// Ten small stack-memory bugs, one per case number. Each overflows with plain 'A' bytes or zeros:
// the point is to see which compiler and library mitigation notices, not to exploit anything.
// Usage: cases N LEN  (LEN is the attacker-controlled length, normally 64)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>

static char src[4096];
__attribute__((noinline)) static void sink(const void *p) { __asm__ volatile("" : : "r"(p) : "memory"); }

__attribute__((noinline)) static int c_strcpy(int n) { char buf[16]; src[n] = 0; strcpy(buf, src); sink(buf); return 0; }
__attribute__((noinline)) static int c_memcpy(int n) { char buf[16]; memcpy(buf, src, n); sink(buf); return 0; }
__attribute__((noinline)) static int c_offbyone(int n) { char buf[16]; for (int i = 0; i <= 16; i++) buf[i] = src[i]; sink(buf); (void)n; return 0; }
__attribute__((noinline)) static int c_loop(int n) { char buf[16]; for (int i = 0; i < n; i++) buf[i] = src[i]; sink(buf); return 0; }
__attribute__((noinline)) static int c_index(int n) { char buf[16]; memset(buf, 0, 16); buf[n] = 'A'; sink(buf); return 0; }
struct user { char name[8]; int is_admin; };
__attribute__((noinline)) static int c_struct(int n) { struct user u = { "", 0 }; src[n < 12 ? n : 12] = 0; strcpy(u.name, src); sink(&u); return u.is_admin != 0; }
__attribute__((noinline)) static int c_sprintf(int n) { char buf[16]; src[n] = 0; sprintf(buf, "%s-%d", src, 12345); sink(buf); return 0; }
__attribute__((noinline)) static int c_overread(int n) { char buf[16] = "secret-in-frame"; char out[256]; memcpy(out, buf, n); sink(out); int s = 0; for (int i = 0; i < n; i++) s += out[i]; return s == 0; }
__attribute__((noinline)) static int c_read(int n) { char buf[16]; int fd = open("/dev/zero", O_RDONLY); ssize_t r = read(fd, buf, n); close(fd); sink(buf); return r < 0; }
__attribute__((noinline)) static int c_vla(int n) { int len = n / 4; char vla[len]; memcpy(vla, src, n); sink(vla); return 0; }

int main(int argc, char **argv) {
    int c = atoi(argv[1]), n = atoi(argv[2]);
    memset(src, 'A', sizeof src - 1);
    int (*f[])(int) = { c_strcpy, c_memcpy, c_offbyone, c_loop, c_index, c_struct, c_sprintf, c_overread, c_read, c_vla };
    int r = f[c](n);
    printf("returned %d\n", r);  // 1 from c_struct means the neighbouring field was silently overwritten
    return 0;
}
