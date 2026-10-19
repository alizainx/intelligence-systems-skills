---
name: x86-arm-riscv-isa-disassembly
id: ISS-082
token_budget: 800
chain_with: [ssa-lifting-type-reconstruction, elf-pe-macho-binary-triage, x86-64-avx-assembly]
description: "Recursive-descent vs linear-sweep disassembly across x86-64, AArch64, and RISC-V, jump-table recovery, ABI calling-convention analysis, and CFG lifting."
---
# `x86-arm-riscv-isa-disassembly` (ISS-082)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Recursive-descent vs linear-sweep disassembly across x86-64, AArch64, and RISC-V, jump-table recovery, ABI calling-convention analysis, and CFG lifting.
- **Chain (`chain_with`)**: `ssa-lifting-type-reconstruction` (ISS-083) -> `elf-pe-macho-binary-triage` (ISS-081) -> `x86-64-avx-assembly` (ISS-005) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Recursive-Descent Control-Flow Law: Follow reachable control-flow targets (direct calls, conditional/unconditional branches, `.eh_frame` function bounds, and pointer tables) rather than blind linear sweep so inline data tables and overlapping instruction bytes never corrupt basic-block boundaries.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Resolve indirect switch jump tables (`jmp [rbase + rindex*8]` or PC-relative `.rodata` offsets) by slicing backward to the unsigned bounds guard (`cmp rindex, MAX_CASE; ja default_label`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Track stack pointer deltas (`sp_delta`) across every instruction (`push`, `sub rsp, imm`, `call`) and flag imbalanced stack merges at basic-block join points.
2. Distinguish non-returning functions (`exit`, `abort`, `__stack_chk_fail`, `panic`) so instructions immediately following `call abort` are not falsely linked as fallthrough edges.
3. Map register arguments to function signatures using target ABI rules (SysV: `rdi, rsi, rdx, rcx, r8, r9`; MS x64: `rcx, rdx, r8, r9`; AArch64: `x0-x7`; RISC-V: `a0-a7`).
4. Identify position-independent RIP/PC-relative addressing (`lea rax, [rip + disp32]`, ARM64 `adrp + add`, RISC-V `auipc + addi`) to resolve global data references.
5. Cross-verify decoded instruction lengths and operands against `objdump -d -M intel` or Capstone/LLVM-MC.

## 5. Verification Gate
- `objdump -d -M intel binary`
