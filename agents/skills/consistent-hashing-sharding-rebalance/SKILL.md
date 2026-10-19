---
name: consistent-hashing-sharding-rebalance
id: ISS-168
token_budget: 800
chain_with: [raft-paxos-consensus-replication, crdt-hlc-causal-consistency, grpc-http3-backpressure-load-shedding]
description: "Partitioned distributed storage: Consistent Hashing with Bounded Loads, Rendezvous (HRW) hashing, virtual nodes, hot-key splitting, and zero-downtime migration."
---
# `consistent-hashing-sharding-rebalance` (ISS-168)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Partitioned distributed storage: Consistent Hashing with Bounded Loads, Rendezvous (HRW) hashing, virtual nodes, hot-key splitting, and zero-downtime migration.
- **Chain (`chain_with`)**: `raft-paxos-consensus-replication` (ISS-161) -> `crdt-hlc-causal-consistency` (ISS-162) -> `grpc-http3-backpressure-load-shedding` (ISS-167) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Karger/Mirrokni Bounded-Load Consistent-Hashing Law: Map each physical node to $V \ge 150$ virtual tokens on the $[0, 2^{64}-1]$ ring (or use Highest Random Weight Rendezvous hashing $\arg\max_{n} \text{hash}(key, n)$) and cap each node's load at $\lceil c \cdot (K / N) \rceil$ ($c = 1.25$), forwarding overflow keys to the next clockwise node with spare capacity so adding/removing a node moves only $O(K/N)$ keys while bounding peak imbalance.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Detect power-law hot keys (`Zipf` skew) via a heavy-hitter Count-Min Sketch / Top-K tracker and append a bounded random salt `key#0..S-1` for read replication or split the hot range dynamically.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use a fast, deterministic, seed-stable 64-bit hash (`xxHash64`, `SipHash-2-4`, `MurmurHash3_x64_128`) — never language-runtime randomized hashes (`Python hash()`, `Go maphash` across restarts) for persistent shard routing.
2. Co-locate related tenant/entity rows on the same shard using a composite partition key `(tenant_id, entity_id)` where `shard = hash(tenant_id)` so single-tenant joins and transactions never cross shards.
3. Execute online shard splits and migrations via a 4-phase state machine: `SourceOnly -> DualWrite/BackfillCatchup -> ReadCutover -> SourceCleanup`, gated by epoch numbers (`ConfigEpoch`) rejected by stale nodes.
4. Place the $R=3$ replicas of each shard across distinct failure domains (`rack`, `availability_zone`, `power_pdu`) on the ring.
5. Verify key movement ratio ($\approx 1/N$) and max-to-mean load ratio ($\le 1.25$) across simulated node additions and removals.

## 5. Verification Gate
- `python3 -c 'import hashlib, bisect; ...'`
