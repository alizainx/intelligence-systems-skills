#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
struct hdr { uint8_t tag; uint64_t len; uint16_t flags; };
_Static_assert(offsetof(struct hdr, len) == 8, "SysV x86-64 aligns uint64_t to 8");
_Static_assert(sizeof(struct hdr) == 24, "tail padding to the max alignment");
_Static_assert(_Alignof(max_align_t) == 16, "stack/alloc alignment is 16 on x86-64");
int main(void) { puts("OK"); return 0; }
