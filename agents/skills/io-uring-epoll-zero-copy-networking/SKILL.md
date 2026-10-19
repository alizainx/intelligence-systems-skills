---
name: io-uring-epoll-zero-copy-networking
id: ISS-166
token_budget: 800
chain_with: [grpc-http3-backpressure-load-shedding, ipc-zero-copy-ringbuffers, c-systems-kernel]
description: "High-performance Linux network & storage I/O: `io_uring` SQ/CQ rings & registered buffers, `epoll` edge-triggered (`EPOLLET`) state machines, and TCP backpressure."
---
# `io-uring-epoll-zero-copy-networking` (ISS-166)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: High-performance Linux network & storage I/O: `io_uring` SQ/CQ rings & registered buffers, `epoll` edge-triggered (`EPOLLET`) state machines, and TCP backpressure.
- **Chain (`chain_with`)**: `grpc-http3-backpressure-load-shedding` (ISS-167) -> `ipc-zero-copy-ringbuffers` (ISS-059) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Thread-Per-Core Share-Nothing & `EPOLLET` Drain Law: Pin one event-loop worker thread per physical CPU core (`pthread_setaffinity_np`, `SO_REUSEPORT` kernel socket sharding) with per-core memory arenas (`0` cross-core mutex locks), and under edge-triggered `EPOLLET`, loop `read()`/`accept4(..., SOCK_NONBLOCK | SOCK_CLOEXEC)` until `errno == EAGAIN` or `EWOULDBLOCK`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In `io_uring`, pre-register fixed buffers (`IORING_REGISTER_BUFFERS`) and file descriptors (`IORING_REGISTER_FILES`), batch Submission Queue Entries (`SQEs`), and submit via a single `io_uring_enter` syscall (`IORING_SETUP_SINGLE_ISSUER | IORING_SETUP_COOP_TASKRUN`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never close or reuse a socket file descriptor or free a read/write buffer while an in-flight `io_uring` SQE references it; cancel via `IORING_OP_ASYNC_CANCEL` and wait for the corresponding CQE completion first.
2. Enforce per-connection high/low write-buffer watermarks: when a slow client's outbound queue exceeds `high_watermark`, stop reading from the upstream source (`backpressure`) or disconnect slow-loris peers.
3. Handle `EINTR` retry loops and partial `write()`/`send()` returns (`0 < n < len` advances buffer offset by `n`) on all stream sockets.
4. Set `TCP_NODELAY` on latency-sensitive RPC sockets and combine header+payload writes via scatter-gather `writev()` (`iovec`) or `MSG_MORE`.
5. Verify zero file-descriptor leaks and zero buffer use-after-free under `ASan` high-concurrency connection churn.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
