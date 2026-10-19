---
name: riscv-rv64gc-assembly
id: ISS-007
token_budget: 800
chain_with: [x86-64-avx-assembly, arm-aarch64-neon-assembly, riscv-privileged-csr-firmware]
description: "RISC-V RV64GC & RVV 1.0 vector assembly, psABI calling conventions, LR/SC forward-progress rules, and RVWMO fences."
---
# `riscv-rv64gc-assembly` (ISS-007)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: RISC-V RV64GC & RVV 1.0 vector assembly, psABI calling conventions, LR/SC forward-progress rules, and RVWMO fences.
- **Chain (`chain_with`)**: `x86-64-avx-assembly` (ISS-005) -> `arm-aarch64-neon-assembly` (ISS-006) -> `riscv-privileged-csr-firmware` (ISS-068) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- RISC-V psABI & RVWMO Law: Keep `sp` (`x2`) 16-byte aligned, preserve `s0-s11` (`x8-x9, x18-x27`) and `fs0-fs11`, and encode exact directional fences (`fence r, rw`, `fence rw, w`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use vector-length-agnostic RVV 1.0 strip-mining loops (`vsetvli t0, a0, e32, m4, ta, ma`) so a single binary scales across `VLEN=128..1024`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Keep `lr.w`/`sc.w` (`lr.d`/`sc.d`) constrained Loops (`<= 16` base ISA instructions, zero loads/stores/jumps/system calls inside) to guarantee hardware forward progress.
2. Issue `fence.i` after self-modifying JIT writes and `sfence.vma` after `satp` or PTE modifications.
3. Save `ra` (`x1`) on stack before nested calls and restore prior to `ret` (`jalr x0, 0(ra)`).
4. Use ` fence iorw, iorw` around MMIO peripheral register accesses on weakly ordered hart implementations.
5. Validate compressed instruction (`RVC`) alignment and linker relaxation (`R_RISCV_RELAX`) with `--no-relax` in boot code.

## 5. Verification Gate
- `riscv64-linux-gnu-gcc -O2 -march=rv64gcv -mabi=lp64d -Wall -Wextra -Werror`
