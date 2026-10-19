---
name: x86-64-avx-assembly
id: ISS-005
token_budget: 800
chain_with: [arm-aarch64-neon-assembly, riscv-rv64gc-assembly, roofline-ilp-simd-optimization]
description: "x86-64 System V & MS ABI assembly, AVX2/AVX-512 SIMD vectorization, red-zone/stack alignment, and cycle-accurate micro-ops."
---
# `x86-64-avx-assembly` (ISS-005)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: x86-64 System V & MS ABI assembly, AVX2/AVX-512 SIMD vectorization, red-zone/stack alignment, and cycle-accurate micro-ops.
- **Chain (`chain_with`)**: `arm-aarch64-neon-assembly` (ISS-006) -> `riscv-rv64gc-assembly` (ISS-007) -> `roofline-ilp-simd-optimization` (ISS-199) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- System V AMD64 ABI Invariant: `%rsp` must be `16-byte` aligned (`%rsp % 16 == 0`) immediately before every `call` instruction; preserve callee-saved `%rbx, %rbp, %r12-%r15`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Write SIMD loops with 4x unrolled `ymm`/`zmm` registers, explicit tail-masking (`k1` or scalar epilogue), and `vzeroupper` before returning to legacy SSE callers.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never touch the 128-byte Red Zone (`-128(%rsp)`) inside kernel code, interrupt handlers, or signal trampolines (`-mno-red-zone`).
2. Eliminate false register dependencies (`lzcnt`/`popcnt`/`tzcnt` destination stalls) via `xor reg, reg` before partial writes.
3. Mark assembly objects with `.section .note.GNU-stack,"",@progbits` to prevent executable stack (`RWE`) security regressions.
4. Use `lfence` after `rdtsc` (`rdtscp`) and `lock cmpxchg` / `xchg` with explicit memory ordering awareness.
5. Verify memory operand alignment (`32-byte` for `vmovdqa`, `64-byte` for AVX-512) or use unaligned `vmovdqu`.

## 5. Verification Gate
- `gcc -O3 -mavx2 -mfma -Wall -Wextra -Werror && objdump -d -M intel`
