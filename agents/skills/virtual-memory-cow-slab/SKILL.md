---
name: virtual-memory-cow-slab
id: ISS-053
token_budget: 800
chain_with: [os-microkernel-capabilities, smp-scheduler-cfs-eevdf, c-systems-kernel]
description: "Physical Buddy Allocator, 4/5-level VMM page tables, Copy-on-Write (CoW) reference-counted faults, Slab/SLUB caches, and SMP TLB shootdowns."
---
# `virtual-memory-cow-slab` (ISS-053)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Physical Buddy Allocator, 4/5-level VMM page tables, Copy-on-Write (CoW) reference-counted faults, Slab/SLUB caches, and SMP TLB shootdowns.
- **Chain (`chain_with`)**: `os-microkernel-capabilities` (ISS-051) -> `smp-scheduler-cfs-eevdf` (ISS-054) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Page-Table & CoW Reference-Count Invariant: Never reuse or free a physical page frame until its atomic reference count reaches `0` AND all remote CPUs that may cache its virtual translation have acknowledged an IPI TLB shootdown (`invlpg`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Order buddy allocator merges via `buddy_pfn = pfn ^ (1UL << order)` in `O(MAX_ORDER)` time, and serve kernel objects (`<= 2048B`) from per-CPU SLUB freelists.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In CoW `do_wp_page()` fault handlers, check `atomic_load(&page->refcount) == 1`: if 1, upgrade PTE to `RW` in-place; if `> 1`, allocate a new frame, copy `4096B`, decrement old refcount atomically, map new frame `RW`, and flush local TLB.
2. Clear `PTE_USER` on all kernel-space (`>= 0xffff800000000000`) mappings and enforce SMEP/SMAP (`CR4.SMEP`, `CR4.SMAP` / ARM `PAN`).
3. Insert guard pages (`PTE_PRESENT = 0`) at the bottom of every kernel stack to trap stack overflows cleanly via Double Fault (`#DF` IST1).
4. Detect SLUB double-free and use-after-free via redzoning and poison patterns (`0x6b` free, `0x5a` alloc) in debug builds.
5. Never allocate blocking memory while holding a page-table spinlock.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
