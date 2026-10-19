#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#define N 1024U
static unsigned long buf[N]; static atomic_uint head, tail;
static void *producer(void *p) {
    (void)p;
    for (unsigned long i = 0; i < 100000; i++) {
        unsigned h = atomic_load_explicit(&head, memory_order_relaxed);
        while (h - atomic_load_explicit(&tail, memory_order_acquire) == N) { }
        buf[h % N] = i; atomic_store_explicit(&head, h + 1, memory_order_release);
    }
    return NULL;
}
int main(void) {
    pthread_t t; pthread_create(&t, NULL, producer, NULL);
    for (unsigned long expect = 0; expect < 100000; expect++) {
        unsigned tl = atomic_load_explicit(&tail, memory_order_relaxed);
        while (atomic_load_explicit(&head, memory_order_acquire) == tl) { }
        if (buf[tl % N] != expect) return 1;     /* FIFO order or lost item */
        atomic_store_explicit(&tail, tl + 1, memory_order_release);
    }
    pthread_join(t, NULL);
    puts("OK");
    return 0;
}
