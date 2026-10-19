---
name: go-concurrent-runtime
id: ISS-014
token_budget: 800
chain_with: [grpc-http3-backpressure-load-shedding, raft-paxos-consensus-replication, io-uring-epoll-zero-copy-networking]
description: "Go structured concurrency (`errgroup`/`context.Context`), escape-analysis heap reduction, channel ownership, and race-free services."
---
# `go-concurrent-runtime` (ISS-014)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Go structured concurrency (`errgroup`/`context.Context`), escape-analysis heap reduction, channel ownership, and race-free services.
- **Chain (`chain_with`)**: `grpc-http3-backpressure-load-shedding` (ISS-167) -> `raft-paxos-consensus-replication` (ISS-161) -> `io-uring-epoll-zero-copy-networking` (ISS-166) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Pike/Thompson CSP Law: Every spawned goroutine must have a deterministic termination condition (`ctx.Done()`), a single channel writer owner that closes the channel, and bounded concurrency (`errgroup.SetLimit(N)`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Accept interfaces, return concrete structs, pass `context.Context` as the first parameter, and pre-allocate slices (`make([]T, 0, cap)`) so hot paths stay on the stack (`go build -gcflags='-m'`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never launch fire-and-forget `go fn()` without an `errgroup.Group` or `sync.WaitGroup` lifecycle bound.
2. Wrap errors with `fmt.Errorf("op: %w", err)` and inspect via `errors.Is` / `errors.As`.
3. Configure explicit `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, and `IdleTimeout` on every `http.Server` and `http.Client`.
4. Avoid copying `sync.Mutex`, `sync.WaitGroup`, or `atomic.Value` by value (`go vet -copylocks`).
5. Prevent slice backing-array retention leaks by copying small subslices out of large network buffers.

## 5. Verification Gate
- `go vet ./... && go test -race -count=1 ./...`
