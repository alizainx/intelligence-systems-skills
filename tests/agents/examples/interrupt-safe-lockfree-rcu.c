#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
/* seqlock: readers retry if the sequence is odd or changed */
static atomic_uint seq; static atomic_ulong a, b;
static void *writer(void *p) {
    (void)p;
    for (unsigned long i = 1; i <= 200000; i++) {
        atomic_fetch_add_explicit(&seq, 1, memory_order_release);
        atomic_store_explicit(&a, i, memory_order_relaxed); atomic_store_explicit(&b, i, memory_order_relaxed);
        atomic_fetch_add_explicit(&seq, 1, memory_order_release);
    }
    return NULL;
}
int main(void) {
    pthread_t t; pthread_create(&t, NULL, writer, NULL);
    for (int n = 0; n < 200000; n++) {
        unsigned s1, s2; unsigned long x, y;
        do {
            s1 = atomic_load_explicit(&seq, memory_order_acquire);
            x = atomic_load_explicit(&a, memory_order_relaxed); y = atomic_load_explicit(&b, memory_order_relaxed);
            atomic_thread_fence(memory_order_acquire);
            s2 = atomic_load_explicit(&seq, memory_order_relaxed);
        } while ((s1 & 1U) || s1 != s2);
        if (x != y) return 1;                   /* torn read observed */
    }
    pthread_join(t, NULL);
    puts("OK");
    return 0;
}
