---
name: jepsen-nemesis-fault-injection
id: ISS-170
token_budget: 800
chain_with: [raft-paxos-consensus-replication, mvcc-ssi-acid-transaction-managers, btree-lsm-wal-storage-engines]
description: "Deterministic Simulation Testing (`FoundationDB`/`TigerBeetle` style), Jepsen Nemesis fault injection (asymmetric partitions, clock skew, fsync stalls), and Elle/Knossos."
---
# `jepsen-nemesis-fault-injection` (ISS-170)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Deterministic Simulation Testing (`FoundationDB`/`TigerBeetle` style), Jepsen Nemesis fault injection (asymmetric partitions, clock skew, fsync stalls), and Elle/Knossos.
- **Chain (`chain_with`)**: `raft-paxos-consensus-replication` (ISS-161) -> `mvcc-ssi-acid-transaction-managers` (ISS-164) -> `btree-lsm-wal-storage-engines` (ISS-163) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Deterministic-Seed Simulation Law: Abstract all network sockets, disk I/O (`fsync` reordering/unflushed-write dropping), timers, and thread scheduling behind a deterministic single-threaded event simulator seeded by a single 64-bit integer `seed`, so any distributed Heisenbug discovered after $10^7$ simulated steps reproduces 100% deterministically in seconds from `--seed <N>`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Record a complete client history of invocation and completion events (`[process, :invoke/:ok/:fail/:info, op, val]`) and verify against linearizability (`Wing & Gong` / `Porcupine`) or transactional dependency graphs (`Elle`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Distinguish `:fail` (definitively rejected before execution) from `:info` (indeterminate timeout / connection reset where the operation MAY or MAY NOT have committed); linearizability checkers must permit `:info` operations to take effect at any point after invocation.
2. Inject Realistic Nemesis faults: asymmetric network partitions (`A <-> B` up, `B <-> C` up, `A <-> C` dropped — breaking transitivity!), leader isolation, pause/SIGSTOP GC stalls, monotonic/wall clock jumps, and un-fsynced disk write loss on power crash.
3. Check Bug-Finding Invariants after every step: no two leaders in the same term, committed log entries never overwritten, conservation of total account balances, and eventual convergence within `T_heal` after faults stop.
4. Shrink failing nemesis + client operation schedules automatically via delta debugging to produce the minimal reproducer trace.
5. Gate distributed storage changes on passing `10,000+` randomized deterministic simulation seeds.

## 5. Verification Gate
- `python3 -c 'import random; ...'`
