---
name: ipc-zero-copy-ringbuffers
id: ISS-059
token_budget: 800
chain_with: [interrupt-safe-lockfree-rcu, io-uring-epoll-zero-copy-networking, ros2-dds-qos-realtime-executors]
description: "Lock-free SPSC/MPMC shared-memory ring buffers, eventfd/futex adaptive wakeups, page-flipping zero-copy IPC, and capability descriptor passing."
---
# `ipc-zero-copy-ringbuffers` (ISS-059)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Lock-free SPSC/MPMC shared-memory ring buffers, eventfd/futex adaptive wakeups, page-flipping zero-copy IPC, and capability descriptor passing.
- **Chain (`chain_with`)**: `interrupt-safe-lockfree-rcu` (ISS-057) -> `io-uring-epoll-zero-copy-networking` (ISS-166) -> `ros2-dds-qos-realtime-executors` (ISS-158) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cache-Line Split & Acquire-Release Ring Law: Place `head` (producer-owned), `tail` (consumer-owned), and read-only `mask`/`capacity` on separate `64-byte` cache lines (`alignas(64)`) and cache the remote index locally until the ring appears full or empty.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce power-of-two capacity (`cap = 2^k`) so unsigned `uint32_t`/`uint64_t` indices increment monotonically and wrap via `idx & (cap - 1)` while `count = head - tail` distinguishes full (`count == cap`) from empty (`count == 0`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Producer writes payload slots FIRST, then executes `atomic_store_explicit(&ring->head, next_head, memory_order_release)`.
2. Consumer executes `atomic_load_explicit(&ring->head, memory_order_acquire)` FIRST, reads payload slots, then updates `tail` with `memory_order_release`.
3. In untrusted shared-memory IPC, copy the ring header index into a local register (`uint32_t h = atomic_load(...)`), validate `h - t <= cap`, and read payload once to prevent TOCTOU double-fetch attacks.
4. Elide `futex_wake` syscalls using an atomic `waiters` flag checked after publishing `head` (`smp_mb()`).
5. Verify zero lost wakeups and zero data races under `TSan` stress loops.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -pthread -fsanitize=thread`
