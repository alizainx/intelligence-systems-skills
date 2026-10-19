---
name: elixir-otp-supervision
id: ISS-034
token_budget: 700
chain_with: [erlang-otp-let-it-crash, raft-paxos-consensus-replication, grpc-http3-backpressure-load-shedding]
description: "Elixir / OTP supervision trees, GenServer non-blocking callbacks, ETS concurrent read tables, and binary pattern matching."
---
# `elixir-otp-supervision` (ISS-034)

## 1. First-Principles Invariant
- Valim/Armstrong 'Let-It-Crash' Supervision Law: Isolate fault domains into supervised `GenServer`/`Task.Supervisor` processes where state is initialized from known-good boot seeds and mailboxes are bounded.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Keep `GenServer.handle_call/3` fast (`< 1ms`); offload heavy initialization to `handle_continue/2` and concurrent reads to `:ets` (`read_concurrency: true`).

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Never call `String.to_atom/1` on untrusted network or user strings (BEAM atom table is non-garbage-collected and caps at ~1M atoms); use `String.to_existing_atom/1`.
2. Enforce sub-binary reference hygiene (`:binary.copy/1`) when extracting small slices from multi-megabyte network binaries.
3. Use `@spec` typespecs and `@enforce_keys` on every `defstruct` and verify with `mix dialyzer`.
4. Apply explicit backpressure in data pipelines via `Broadway` or `GenStage` rather than unbounded `Task.async` spawns.
5. Match binary network frames directly in function heads (`<<version::8, len::unsigned-big-32, payload::binary-size(len)>>`).

## 4. Verification Gate
- `mix compile --warnings-as-errors && mix test`
