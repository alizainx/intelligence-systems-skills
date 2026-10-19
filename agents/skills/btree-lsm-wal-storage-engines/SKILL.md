---
name: btree-lsm-wal-storage-engines
id: ISS-163
token_budget: 800
chain_with: [mvcc-ssi-acid-transaction-managers, vfs-journaling-cow-filesystems, sql-query-planner-acid]
description: "Database storage engines: Write-Ahead Logging (ARIES recovery), B+Tree latch crabbing & slotted pages, LSM-Tree (MemTable, SSTables, Bloom filters, Leveled Compaction)."
---
# `btree-lsm-wal-storage-engines` (ISS-163)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Database storage engines: Write-Ahead Logging (ARIES recovery), B+Tree latch crabbing & slotted pages, LSM-Tree (MemTable, SSTables, Bloom filters, Leveled Compaction).
- **Chain (`chain_with`)**: `mvcc-ssi-acid-transaction-managers` (ISS-164) -> `vfs-journaling-cow-filesystems` (ISS-055) -> `sql-query-planner-acid` (ISS-030) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- ARIES Write-Ahead Logging & Torn-Page Law: Before flushing a dirty buffer-pool page $P$ to disk, all WAL records up to `P.pageLSN` must be `fsync`ed (`flushedLSN >= P.pageLSN`), and before acknowledging `COMMIT` to a client, the transaction's commit WAL record must be `fsync`ed (`flushedLSN >= commitLSN`) with `CRC32C` frame checksums.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In LSM-Trees (`RocksDB`/`Pebble` style), guard every immutable SSTable with a Block-Based Bloom Filter (`10 bits/key` -> `< 1%` false-positive rate) and Fence Pointers (`min_key..max_key` index block in RAM) so point lookups skip `99%` of non-matching disk reads.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Acquire B+Tree page latches using Latch Crabbing (lock parent -> lock child -> if child is safe against split/merge, immediately release parent latch) and never hold a page latch across disk I/O.
2. Implement ARIES 3-phase crash recovery (`Analysis -> Redo (Repeating History from min RecLSN) -> Undo (in reverse LSN order emitting Compensation Log Records CLRs)`) so repeated crashes during recovery remain idempotent.
3. Rate-limit background LSM compaction I/O and stall MemTable writes smoothly when `L0` file count approaches the stall threshold to prevent latency cliffs.
4. Align slotted pages to `4 KiB` / `16 KiB` hardware block boundaries and write checkpoints atomically via doublewrite buffers or CoW shadow paging to defeat torn page writes.
5. Verify crash consistency by killing/truncating the WAL mid-transaction and asserting zero committed data loss and zero corrupt pages.

## 5. Verification Gate
- `python3 -c 'import zlib, struct; ...'`
