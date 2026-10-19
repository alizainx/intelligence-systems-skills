---
name: grpc-http3-backpressure-load-shedding
id: ISS-167
token_budget: 800
chain_with: [io-uring-epoll-zero-copy-networking, consistent-hashing-sharding-rebalance, two-phase-commit-saga-orchestration]
description: "Resilient RPC microservices: deadline propagation, token-bucket & Little's Law concurrency limits (`Vegas`/`Gradient2`), circuit breakers, and retry storms."
---
# `grpc-http3-backpressure-load-shedding` (ISS-167)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Resilient RPC microservices: deadline propagation, token-bucket & Little's Law concurrency limits (`Vegas`/`Gradient2`), circuit breakers, and retry storms.
- **Chain (`chain_with`)**: `io-uring-epoll-zero-copy-networking` (ISS-166) -> `consistent-hashing-sharding-rebalance` (ISS-168) -> `two-phase-commit-saga-orchestration` (ISS-165) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Little's Law Concurrency-Cap & Retry-Budget Law: Bound in-flight concurrency dynamically ($L = \lambda W$) via adaptive queueing limits (`max_inflight`) and shed excess load immediately at ingress (`HTTP 429` / `gRPC RESOURCE_EXHAUSTED` using LIFO + CoDel queue sojourn time), while capping client retries via a token-bucket Retry Budget (`<= 10%` of total request volume, max `2` attempts with full-jitter exponential backoff $t \sim \mathcal{U}(0, \min(T_{\max}, b \cdot 2^k))$).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Propagate remaining caller deadlines (`grpc-timeout` / `X-Deadline-Unix-Ms`) across every downstream hop and abort work immediately if remaining budget $< 5\text{ ms}$.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Retry ONLY idempotent operations (or requests carrying an explicit `Idempotency-Key` UUID) on transient transport/overload errors (`UNAVAILABLE`, `DEADLINE_EXCEEDED` only if budget remains) — NEVER retry `INVALID_ARGUMENT`, `PERMISSION_DENIED`, or `INTERNAL` crashes.
2. In multi-tier fanout trees, allow retries ONLY at a single designated layer (top-level client or leaf proxy) to prevent $3^k$ multiplicative retry amplification storms.
3. Use Hedged Requests (sending a backup read after the `p95` latency threshold) only for read-only idempotent queries within a `5%` hedging token budget.
4. Enforce strict protobuf/JSON message size limits (`max_receive_message_length = 4 MiB`) and connection keepalive pings.
5. Verify graceful degradation under `5x` overload injection: `p99` latency of accepted requests remains bounded while shed requests fail in `< 1 ms`.

## 5. Verification Gate
- `python3 -c 'import random, time; ...'`
