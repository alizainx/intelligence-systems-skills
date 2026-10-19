---
name: arm-aarch64-neon-assembly
id: ISS-006
token_budget: 800
chain_with: [x86-64-avx-assembly, arm-cortex-m-baremetal-cmsis, riscv-rv64gc-assembly]
description: "ARMv8/v9 AArch64 PCS ABI, NEON/SVE SIMD intrinsics, weakly-ordered memory barriers (DMB/DSB/ISB), and LDXR/STXR atomics."
---
# `arm-aarch64-neon-assembly` (ISS-006)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ARMv8/v9 AArch64 PCS ABI, NEON/SVE SIMD intrinsics, weakly-ordered memory barriers (DMB/DSB/ISB), and LDXR/STXR atomics.
- **Chain (`chain_with`)**: `x86-64-avx-assembly` (ISS-005) -> `arm-cortex-m-baremetal-cmsis` (ISS-066) -> `riscv-rv64gc-assembly` (ISS-007) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- AAPCS64 Stack & Link Invariant: `SP` (`x31`) must remain `16-byte` aligned (`SP mod 16 == 0`) at every public interface and memory access; preserve `x19-x29` and `d8-d15`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use Load-Acquire/Store-Release (`ldar`/`stlr`) or LSE atomics (`ldaddal`, `casal`) instead of heavy full-system `dmb sy` barriers where acquire-release ordering suffices.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Always pair `x29` (FP) and `x30` (LR) saves via `stp x29, x30, [sp, #-N]!` where `N` is a multiple of 16.
2. Follow every page-table (`TTBR0_EL1`/`TTBR1_EL1`) or system-register (`SCTLR_EL1`) write with `dsb ish` + `isb`.
3. Clear exclusive monitor state (`clrex`) on context switch paths to prevent spurious `stxr` store successes.
4. Vectorize contiguous arrays with `ld1`/`st1` NEON or predicate-driven SVE (`whilelt p0.s, x0, x1`) for zero-epilogue loops.
5. Enforce Pointer Authentication (`PACIASP`/`AUTIASP`) and Branch Target Identification (`BTI c`) in hardened prologues.

## 5. Verification Gate
- `aarch64-linux-gnu-gcc -O2 -Wall -Wextra -Werror -march=armv8.2-a+lse+simd`
