---
name: erlang-beam-fault-tolerance
id: ISS-035
token_budget: 800
chain_with: [elixir-otp-supervision, raft-paxos-consensus-replication, crdt-hlc-causal-consistency]
description: "Erlang/OTP 26+ BEAM soft-realtime scheduling, selective receive optimization, monitor/link fault isolation, and `:persistent_term`."
---
# `erlang-beam-fault-tolerance` (ISS-035)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Erlang/OTP 26+ BEAM soft-realtime scheduling, selective receive optimization, monitor/link fault isolation, and `:persistent_term`.
- **Chain (`chain_with`)**: `elixir-otp-supervision` (ISS-034) -> `raft-paxos-consensus-replication` (ISS-161) -> `crdt-hlc-causal-consistency` (ISS-162) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Armstrong Share-Nothing Process Law: Processes share zero memory, communicate exclusively via asynchronous immutable message copying (or refc binaries `> 64B`), and handle unknown messages without growing unbounded mailboxes.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `erlang:monitor(process, Pid)` with unique reference tagging (`make_ref()`) so `receive {Ref, Reply} -> ... after Timeout -> ... end` uses the BEAM compiler's `O(1)` mailbox mark optimization.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Always include a catch-all `handle_info(_Unknown, State)` clause and `after Timeout` clause in bare `receive` blocks to prevent mailbox memory exhaustion.
2. Store read-mostly cluster configuration in `persistent_term` for zero-copy `O(1)` reads across schedulers.
3. Keep NIFs (`erl_nif`) under `< 1ms` execution slice or yield via `enif_consume_timeslice` / dirty schedulers.
4. Specify explicit bit-syntax endianness and signedness (`<<Val:32/big-unsigned-integer>>`).
5. Verify type contracts across OTP behaviours (`gen_server`, `gen_statem`, `supervisor`) using `dialyzer` and `eqWAlizer`.

## 5. Verification Gate
- `rebar3 compile && rebar3 dialyzer && rebar3 eunit`
