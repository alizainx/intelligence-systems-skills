---
name: two-phase-commit-saga-orchestration
id: ISS-165
token_budget: 800
chain_with: [mvcc-ssi-acid-transaction-managers, grpc-http3-backpressure-load-shedding, raft-paxos-consensus-replication]
description: "Distributed transactions: Presumed-Abort Two-Phase Commit (2PC), Transactional Outbox + Change-Data-Capture (CDC), and Saga orchestration with idempotent compensations."
---
# `two-phase-commit-saga-orchestration` (ISS-165)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Distributed transactions: Presumed-Abort Two-Phase Commit (2PC), Transactional Outbox + Change-Data-Capture (CDC), and Saga orchestration with idempotent compensations.
- **Chain (`chain_with`)**: `mvcc-ssi-acid-transaction-managers` (ISS-164) -> `grpc-http3-backpressure-load-shedding` (ISS-167) -> `raft-paxos-consensus-replication` (ISS-161) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Transactional-Outbox & Commutative-Compensation Law: Never dual-write directly to a local database AND an external message broker/RPC in the same request path (if the process crashes between DB commit and broker publish, state diverges permanently); instead, insert the outgoing event into a local `outbox` table inside the SAME ACID database transaction and relay it asynchronously with an `idempotency_key`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In Saga workflows ($T_1 \to T_2 \to \dots \to T_n$ with compensations $C_{k-1} \to \dots \to C_1$), design every forward step $T_k$ and compensating action $C_k$ to be strictly idempotent, commutative (handling out-of-order late arrival where $C_k$ arrives before $T_k$), and retriable until success.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In Two-Phase Commit (`2PC`), participants voting `YES` in Phase 1 (`PREPARE`) must write a durable `PREPARED` WAL record and hold locks until the Coordinator's `COMMIT` or `ABORT` decision is received.
2. Implement a Reservation/Pending pattern (e.g., `balance_reserved += amt`) during forward Saga steps so concurrent readers see explicit in-flight state rather than dirty uncommitted balances (`Semantic Lock` countermeasure).
3. Persist the Saga Orchestrator's state transitions in a durable state machine so a crashed orchestrator resumes forward or backward recovery deterministically.
4. Route poisoned events that fail compensation after $N$ retries to a Dead-Letter Queue (`DLQ`) with an operator alert and full correlation trace.
5. Test every Saga workflow by injecting failures at each step $k \in [1, n]$ and during compensation step $C_j$.

## 5. Verification Gate
- `python3 -c 'import uuid; ...'`
