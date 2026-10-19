---
name: ssa-lifting-type-reconstruction
id: ISS-083
token_budget: 800
chain_with: [ssa-construction-dominance-frontier, x86-arm-riscv-isa-disassembly, mba-control-flow-deobfuscation]
description: "Binary-to-SSA IR lifting (Ghidra P-Code / Binary Ninja LLIL-HLIL), stack-frame variable recovery, structural control-flow structuring, and constraint type recovery."
---
# `ssa-lifting-type-reconstruction` (ISS-083)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Binary-to-SSA IR lifting (Ghidra P-Code / Binary Ninja LLIL-HLIL), stack-frame variable recovery, structural control-flow structuring, and constraint type recovery.
- **Chain (`chain_with`)**: `ssa-construction-dominance-frontier` (ISS-074) -> `x86-arm-riscv-isa-disassembly` (ISS-082) -> `mba-control-flow-deobfuscation` (ISS-087) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- TIE / Constraint-Based Type-Inference Law: Lift raw machine instructions into architecture-neutral SSA IR, eliminate dead flag writes (`EFLAGS`/`NZCV` dead-code elimination), and infer lattice types (`bot < ptr(T) / int32 / uint32 / struct{offset: T} < top`) from memory dereferences and signed/unsigned comparison opcodes.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Partition the stack frame into disjoint local variables and struct arrays by clustering `[rbp - disp]` / `[sp + disp]` base-offset accesses and propagating pointer aliasing constraints.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Distinguish signed vs unsigned integer types directly from branch condition codes (`jg`/`jl`/`sar`/`idiv` => `signed`; `ja`/`jb`/`shr`/`div` => `unsigned`).
2. Structure irreducible or complex CFGs into clean high-level ASTs (`if/else`, `while`, `for`, `switch`, `break/continue`) using interval/region analysis without emitting `goto` spaghetti unless irreducible loops exist.
3. Fold compiler strength-reduction idioms back into readable source arithmetic (e.g., magic-number multiplication `(x * 0x55555556) >> 32` -> `x / 3`).
4. Propagate known libc/OS API prototypes (`memcpy(void*, const void*, size_t)`) forward and backward across SSA def-use edges.
5. Verify decompiled logic by recompiling the recovered C code and comparing I/O behavior against the original binary.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
