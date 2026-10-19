---
name: graph-coloring-linear-scan-regalloc
id: ISS-077
token_budget: 800
chain_with: [ssa-construction-dominance-frontier, x86-64-avx-assembly, elf-pe-macho-linker-relocations]
description: "Instruction selection (Maximal Munch / tree-pattern BURS), Liveness interference graphs, Chaitin-Briggs/Iterated Register Coalescing, and Linear Scan."
---
# `graph-coloring-linear-scan-regalloc` (ISS-077)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Instruction selection (Maximal Munch / tree-pattern BURS), Liveness interference graphs, Chaitin-Briggs/Iterated Register Coalescing, and Linear Scan.
- **Chain (`chain_with`)**: `ssa-construction-dominance-frontier` (ISS-074) -> `x86-64-avx-assembly` (ISS-005) -> `elf-pe-macho-linker-relocations` (ISS-078) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- George-Appel Iterated Coalescing & SSA-Tree Law: Because the interference graph of strict SSA programs is chordal, compute exact live intervals or run `Build -> Simplify -> Coalesce (Briggs/George conservative criterion) -> Freeze -> PotentialSpill -> Select` so move instructions are coalesced without introducing new spills.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use Poletto-Sarkar Linear Scan (`O(V log V)`) for fast JIT compilation tiers and Iterated Register Coalescing / Greedy Eviction with live-range splitting for AOT optimizing backends.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Model ISA register constraints (x86 `idiv` implicit `RAX:RDX`, shift counts in `RCX`, ABI call clobbers) via pre-colored virtual registers and explicit parallel copy hints before register allocation.
2. When spilling a virtual register to a stack slot (`[rbp - offset]`), split its live range into tiny reload/spill segments around each use/def and recompute liveness.
3. Prefer Rematerialization (recomputing constants `mov reg, imm` or stack-frame addresses `lea reg, [rbp - off]`) over stack loads when spilling cheap values.
4. Ensure prologue/epilogue insertion saves every clobbered callee-saved physical register and aligns the stack frame to the target ABI (`16 bytes`).
5. Verify register allocation correctness by simulating the allocated machine IR against the pre-allocation virtual-register IR.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
