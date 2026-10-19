#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
/* nmemb * size must be proven not to overflow before allocating */
static void *xalloc(size_t nmemb, size_t size) {
    if (size != 0 && nmemb > SIZE_MAX / size) return NULL;
    return calloc(nmemb, size);
}
int main(void) {
    void *ok = xalloc(16, 8);
    if (!ok) return 1;
    free(ok);
    if (xalloc(SIZE_MAX / 2 + 1, 2) != NULL) return 2;
    puts("OK");
    return 0;
}
