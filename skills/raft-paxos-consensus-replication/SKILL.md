---
name: raft-paxos-consensus-replication
id: ISS-161
token_budget: 700
chain_with: [crdt-hlc-causal-consistency, btree-lsm-wal-storage-engines, jepsen-nemesis-fault-injection]
description: "Raft & Multi-Paxos replicated state machines, Leader Election & Log Matching invariants, `fsync` persistence order, ReadIndex linearizable reads, and membership changes."
---
# `raft-paxos-consensus-replication` (ISS-161)

## 1. First-Principles Invariant
- Ongaro/Lamport Election-Safety & Commit-Persistence Law: A node MUST `fsync` (`fdatasync`) `currentTerm`, `votedFor`, and appended `log[]` entries to durable non-volatile storage BEFORE sending any `RequestVote` or `AppendEntries` RPC response, and a leader may NEVER commit log entries from a previous term by counting replicas alone (it must commit an entry from its `currentTerm` first, `Raft Figure 8`).

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Serve linearizable reads without writing a log entry by recording `readIndex = commitIndex`, confirming leadership via a heartbeat quorum round (`ReadIndex`), and waiting until `lastApplied >= readIndex`.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Enforce the Log Matching Invariant in `AppendEntries`: reject the RPC if `prevLogIndex` is missing or `log[prevLogIndex].term != prevLogTerm`.
2. Enforce the Election Restriction in `RequestVote`: grant vote ONLY if the candidate's log is at least as up-to-date as the voter's (`lastLogTerm > myLastTerm || (lastLogTerm == myLastTerm && lastLogIndex >= myLastIndex)`).
3. Implement Pre-Vote (`RequestPreVote`) so a partitioned minority node whose election timer fires repeatedly does not increment its term and disrupt the stable cluster leader upon heal.
4. Execute cluster membership changes exclusively via Joint Consensus (`C_old,new`) or single-server-at-a-time transitions after the leader commits an entry in its current term.
5. Verify linearizability under randomized network partitions, packet drops, and crash-restarts (`Porcupine` / `Jepsen` history checker).

## 4. Verification Gate
- `python3 -c 'import heapq; ...'`
