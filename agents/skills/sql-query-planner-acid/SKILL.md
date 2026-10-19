---
name: sql-query-planner-acid
id: ISS-030
token_budget: 800
chain_with: [btree-lsm-wal-storage-engines, mvcc-ssi-acid-transaction-managers, zero-injection-context-parsers]
description: "PostgreSQL/SQLite/MySQL sargable indexing, MVCC isolation levels, window functions, CTEs, and zero-lock online schema migrations."
---
# `sql-query-planner-acid` (ISS-030)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: PostgreSQL/SQLite/MySQL sargable indexing, MVCC isolation levels, window functions, CTEs, and zero-lock online schema migrations.
- **Chain (`chain_with`)**: `btree-lsm-wal-storage-engines` (ISS-163) -> `mvcc-ssi-acid-transaction-managers` (ISS-164) -> `zero-injection-context-parsers` (ISS-093) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Codd/Stonebraker Relational & Sargability Law: Keep predicates sargable (`created_at >= $1 AND created_at < $2` — never `DATE(created_at) = $1`), enforce composite B-tree column order (`Equality -> Sort -> Range`), and verify execution plans with `EXPLAIN (ANALYZE, BUFFERS)`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use keyset (cursor) pagination (`WHERE (created_at, id) < ($1, $2) ORDER BY created_at DESC, id DESC LIMIT 50`) instead of `OFFSET N` (`O(N)` scan degradation).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use parameterized bind variables (`$1`, `?`) exclusively; never interpolate strings into SQL DDL/DML.
2. Prevent deadlocks by acquiring row locks (`SELECT ... FOR UPDATE`) in deterministic ascending primary-key order.
3. Use `SERIALIZABLE` or `REPEATABLE READ` (or explicit `FOR UPDATE` / unique constraints) to prevent write skew and lost updates.
4. Enforce domain integrity in the schema via `NOT NULL`, `CHECK (...)`, foreign keys with indexed child columns, and `STRICT` tables.
5. Execute production DDL in expand-contract phases (`CREATE INDEX CONCURRENTLY`, `ADD CONSTRAINT ... NOT VALID` then `VALIDATE`).

## 5. Verification Gate
- `sqlite3 :memory: 'PRAGMA foreign_keys=ON; EXPLAIN QUERY PLAN ...'`
