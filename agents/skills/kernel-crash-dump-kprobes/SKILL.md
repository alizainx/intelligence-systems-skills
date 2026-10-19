---
name: kernel-crash-dump-kprobes
id: ISS-060
token_budget: 800
chain_with: [elf-pe-macho-binary-triage, linux-kernel-modules-ebpf-lsm, binary-search-git-bisect-root-cause]
description: "Kernel panic/oops stack unwinder (DWARF `.eh_frame`/ORC), kdump/vmcore crash capture, kprobes/ftrace dynamic instrumentation, and kgdb."
---
# `kernel-crash-dump-kprobes` (ISS-060)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Kernel panic/oops stack unwinder (DWARF `.eh_frame`/ORC), kdump/vmcore crash capture, kprobes/ftrace dynamic instrumentation, and kgdb.
- **Chain (`chain_with`)**: `elf-pe-macho-binary-triage` (ISS-081) -> `linux-kernel-modules-ebpf-lsm` (ISS-062) -> `binary-search-git-bisect-root-cause` (ISS-187) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lockless Panic & ORC Unwinder Law: Crash-dump and panic paths must execute completely locklessly (using `atomic_cmpxchg` to elect a single panic CPU, halting other CPUs via NMI, and writing to polling UART/pstore/kexec without allocating memory or taking locks).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Unwind stacks deterministically using ORC/DWARF frame tables with strict stack-bounds validation (`fp >= stack_bottom && fp + 16 <= stack_top`) so corrupted frame pointers never trigger recursive page faults during an Oops.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Guard memory reads inside stack unwinders and symbol resolvers (`kallsyms`) with fault-tolerant `copy_from_kernel_nofault()`.
2. When arming `kprobes` (`int3` / `brk`), patch instruction bytes atomically via text-poke mappings and single-step out-of-line buffers (`SSOL`).
3. Preserve crash logs across warm reboots using `pstore`/`ramoops` ring buffers with Reed-Solomon ECC.
4. Decode fault addresses (`CR2` / `FAR_EL1` / `stval`) and instruction pointers into `symbol+offset/size` using embedded sorted symbol tables.
5. Test panic handlers by injecting synthetic null-deref, stack-overflow (`#DF`), and NMI watchdog timeouts.

## 5. Verification Gate
- `gcc -std=c11 -O2 -fasynchronous-unwind-tables -Wall -Wextra -Werror`
