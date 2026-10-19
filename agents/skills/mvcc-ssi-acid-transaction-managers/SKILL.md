---
name: mvcc-ssi-acid-transaction-managers
id: ISS-164
token_budget: 800
chain_with: [btree-lsm-wal-storage-engines, two-phase-commit-saga-orchestration, sql-query-planner-acid]
description: "Multi-Version Concurrency Control (MVCC `[xmin, xmax)` tuple visibility), Snapshot Isolation, Serializable Snapshot Isolation (SSI `rw`-antidependency cycles), and Deadlock Detection."
---
# `mvcc-ssi-acid-transaction-managers` (ISS-164)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Multi-Version Concurrency Control (MVCC `[xmin, xmax)` tuple visibility), Snapshot Isolation, Serializable Snapshot Isolation (SSI `rw`-antidependency cycles), and Deadlock Detection.
- **Chain (`chain_with`)**: `btree-lsm-wal-storage-engines` (ISS-163) -> `two-phase-commit-saga-orchestration` (ISS-165) -> `sql-query-planner-acid` (ISS-030) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cahill/Fekete SSI Dangerous-Structure Law: Snapshot Isolation (`SI`) eliminates dirty/non-repeatable/phantom reads with zero read locks (readers read the tuple version whose `[xmin, xmax)` spans the transaction's `snapshot`), and promotes to full ACID `SERIALIZABLE` (`SSI`) by tracking `rw-antidependency` edges ($T_1 \xrightarrow{rw} T_2$ when $T_2$ overwrites a datum read by concurrent $T_1$) and aborting when two consecutive `rw` edges $T_1 \xrightarrow{rw} T_2 \xrightarrow{rw} T_3$ form a dangerous structure where $T_3$ commits first.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce First-Committer-Wins (or First-Updater-Wins) on write-write conflicts: if concurrent transaction $T_b$ modifies a row already modified by uncommitted or post-snapshot-committed $T_a$, abort $T_b$ with `40001 serialization_failure`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Construct each transaction's `Snapshot = (xmin, xmax, active_xids[])` atomically: a tuple version is visible iff its creator `xmin` committed before the snapshot (`xmin < snapshot.xmax && xmin not in active_xids`) AND its deleter `xmax` is either empty, aborted, or invisible to the snapshot.
2. Keep `SIREAD` predicate locks (page/index-gap/tuple granularity) in shared memory even after a reader transaction commits until all concurrent overlapping read-write transactions complete.
3. Detect blocking lock-wait cycles via a periodic Wait-For Graph cycle detector (or `wait-die`/`wound-wait` timestamp ordering) and abort the youngest victim transaction.
4. Advance the global `OldestActiveSnapshotXid` horizon continuously so vacuum/GC reclaims dead MVCC tuple versions without table bloat.
5. Verify immunity to Dirty Read, Lost Update, Write Skew, and Read-Only Transaction Anomaly via concurrent schedule interleaving tests.

## 5. Verification Gate
- `python3 -c 'import collections; ...'`
