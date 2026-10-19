---
name: vfs-journaling-cow-filesystems
id: ISS-055
token_budget: 800
chain_with: [btree-lsm-wal-storage-engines, pcie-nvme-virtio-dma-drivers, c-systems-kernel]
description: "VFS dentry/inode/page caches, write-ahead journaling (JBD2 ordered mode), Copy-on-Write B-tree filesystems, and crash-consistency barriers."
---
# `vfs-journaling-cow-filesystems` (ISS-055)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: VFS dentry/inode/page caches, write-ahead journaling (JBD2 ordered mode), Copy-on-Write B-tree filesystems, and crash-consistency barriers.
- **Chain (`chain_with`)**: `btree-lsm-wal-storage-engines` (ISS-163) -> `pcie-nvme-virtio-dma-drivers` (ISS-056) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Write-Ahead Logging & Ordered-Data Law: Data blocks referenced by a metadata transaction must be flushed to non-volatile media (`REQ_PREFLUSH | REQ_FUA`) BEFORE the journal commit record is written, and the journal commit record must flush BEFORE in-place checkpoint metadata is overwritten.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce a strict VFS dentry/inode lock hierarchy: parent directory `i_rwsem` before child `i_rwsem`, and topological ascending inode-number ordering on cross-directory `rename()` (`s_vfs_rename_mutex`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Attach `CRC32C` checksums and generation numbers to every superblock, B-tree node, inode, and journal descriptor block.
2. Use RCU-walk (`LOOKUP_RCU`) with sequence counters (`seqcount_t`) on the dcache fastpath, falling back to ref-walk only on cache miss or concurrent rename.
3. In CoW filesystems, propagate block updates bottom-up to a new root pointer and flip the superblock atomically only after a barrier flush.
4. Prevent integer overflow in `lseek(fd, offset, whence)` and `read`/`write` (`offset + count > MAX_LFS_FILESIZE`).
5. Test crash recovery against power-loss block-device simulators that drop or reorder un-flushed writes.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
