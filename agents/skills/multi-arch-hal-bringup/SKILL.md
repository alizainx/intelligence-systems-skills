---
name: multi-arch-hal-bringup
id: ISS-058
token_budget: 800
chain_with: [x86-64-avx-assembly, arm-aarch64-neon-assembly, riscv-rv64gc-assembly]
description: "Multi-architecture Kernel Hardware Abstraction Layer (HAL) across x86-64, AArch64, and RISC-V64 (`arch/` interface, IPIs, timers, MMU traits)."
---
# `multi-arch-hal-bringup` (ISS-058)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Multi-architecture Kernel Hardware Abstraction Layer (HAL) across x86-64, AArch64, and RISC-V64 (`arch/` interface, IPIs, timers, MMU traits).
- **Chain (`chain_with`)**: `x86-64-avx-assembly` (ISS-005) -> `arm-aarch64-neon-assembly` (ISS-006) -> `riscv-rv64gc-assembly` (ISS-007) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Clean HAL Boundary Law: Zero `#ifdef __x86_64__` / `#ifdef __aarch64__` conditionals inside core `kernel/`, `mm/`, `fs/`, or `net/` directories; all ISA-specific registers, PTE bit layouts, and trap frames are isolated behind `include/hal/*.h`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Normalize hardware traps and syscalls into a unified `struct hal_trap_frame` and abstract PTE flags (`HAL_PTE_READ | HAL_PTE_WRITE | HAL_PTE_EXEC | HAL_PTE_USER | HAL_PTE_GLOBAL`) translated only inside `arch/<isa>/mmu.c`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Unify per-CPU variable access (`hal_this_cpu()`) via `GS_BASE` on x86-64, `TPIDR_EL1` on AArch64, and `tp` (`x4`) / `sscratch` on RISC-V64.
2. Provide monotonic nanosecond timekeeping (`hal_clock_ns()`) across invariant TSC, ARM Generic Timer (`CNTPCT_EL0`), and RISC-V `rdtime`.
3. Abstract Inter-Processor Interrupts (`hal_send_ipi(cpu_mask, vector)`) across x2APIC ICR, GICv3 SGI (`ICC_SGI1R_EL1`), and RISC-V SBI IPI / ACLINT.
4. Verify structure sizes and offsets at compile time using `_Static_assert` across all 3 cross-compilers.
5. Boot-test all 3 architectures in headless QEMU (`qemu-system-x86_64`, `qemu-system-aarch64`, `qemu-system-riscv64`).

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
