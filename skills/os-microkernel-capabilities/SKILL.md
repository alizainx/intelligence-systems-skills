---
name: os-microkernel-capabilities
id: ISS-051
token_budget: 700
chain_with: [virtual-memory-cow-slab, smp-scheduler-cfs-eevdf, seccomp-landlock-namespace-jails]
description: "seL4/Fuchsia-style capability-based microkernels, CNode/CSpace object tables, synchronous IPC fastpaths, and user-space driver isolation."
---
# `os-microkernel-capabilities` (ISS-051)

## 1. First-Principles Invariant
- Liedtke Minimality & Capability Law: A concept belongs inside the kernel (`EL1`/`Ring 0`) only if moving it to user space (`EL0`/`Ring 3`) prevents implementing required system security; all authority is mediated by unforgeable Capability tokens (`CNode` slots with `R/W/Grant` rights).

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Design IPC endpoints so register-only messages (`<= 4-8` words) transfer directly from sender to receiver registers on the synchronous `Call`/`ReplyRecv` fastpath without touching memory queues.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Enforce W^X across all kernel and user page mappings (`PTE_WRITABLE && PTE_EXECUTABLE` is structurally forbidden).
2. Verify capability derivation trees (CDT) on `Revoke`/`Delete` so revoking a parent capability deterministically invalidates all derived children.
3. Bound all kernel syscalls to constant `O(1)` WCET or make long operations preemptible via continuation checkpoints.
4. Isolate user-space PCIe/DMA device drivers behind IOMMU (`VT-d`/`SMMU`) domains bound to capability frames.
5. Validate every user pointer and capability slot index before dereferencing inside syscall handlers.

## 4. Verification Gate
- `gcc -ffreestanding -nostdlib -mno-red-zone -Wall -Wextra -Werror`
