#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { unsigned char *p; size_t n; int live; } buf_t;
static int buf_write(buf_t *b, size_t off, const void *src, size_t len) {
    if (!b->live || off > b->n || len > b->n - off) return -1;   /* no UAF, no OOB, no wrap */
    memcpy(b->p + off, src, len); return 0;
}
int main(void) {
    buf_t b = { malloc(8), 8, 1 };
    if (!b.p) return 1;
    if (buf_write(&b, 0, "12345678", 8) != 0) return 2;
    if (buf_write(&b, 4, "12345", 5) == 0) return 3;             /* spills past the end */
    if (buf_write(&b, SIZE_MAX, "x", 1) == 0) return 4;          /* off+len would wrap */
    free(b.p); b.p = NULL; b.live = 0;
    if (buf_write(&b, 0, "x", 1) == 0) return 5;                 /* use-after-free refused */
    puts("OK");
    return 0;
}
