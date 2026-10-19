---
name: riscv-privileged-csr-firmware
id: ISS-068
token_budget: 800
chain_with: [riscv-rv64gc-assembly, multi-arch-hal-bringup, arm-cortex-m-baremetal-cmsis]
description: "RISC-V Privileged Architecture (M/S/U modes), CSR trap handling (`mtvec`/`mcause`/`mepc`), PMP physical memory protection, and CLINT/PLIC."
---
# `riscv-privileged-csr-firmware` (ISS-068)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: RISC-V Privileged Architecture (M/S/U modes), CSR trap handling (`mtvec`/`mcause`/`mepc`), PMP physical memory protection, and CLINT/PLIC.
- **Chain (`chain_with`)**: `riscv-rv64gc-assembly` (ISS-007) -> `multi-arch-hal-bringup` (ISS-058) -> `arm-cortex-m-baremetal-cmsis` (ISS-066) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- RISC-V Trap & CSR Atomicity Law: Manipulate Control and Status Registers (`mstatus`, `mie`, `mip`, `satp`) using atomic single-instruction CSR read-modify-write ops (`csrrw`, `csrrs`, `csrrc`) and swap `sp` with `mscratch` upon M-mode trap entry from U/S mode.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Program Physical Memory Protection (`pmpaddr0..15`, `pmpcfg0..3`) in M-mode with the Lock (`L`) bit set on firmware text/rodata before dropping to S/U mode via `mret`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Align trap handler entry points (`mtvec`/`stvec`) to `4-byte` (Direct mode) or `64-byte` (Vectored mode) boundaries.
2. For synchronous ecalls (`mcause == 8, 9, 11`), advance `mepc += 4` before executing `mret` so the trap does not re-execute infinitely.
3. Claim external interrupts on PLIC by reading `PLIC_CLAIM(hart)` and signal completion by writing the claimed ID back to `PLIC_CLAIM(hart)`.
4. Program 64-bit `mtimecmp` safely on RV32 using the high-low-high sequence (`mtimecmp_hi = -1; mtimecmp_lo = lo; mtimecmp_hi = hi;`) to avoid spurious timer interrupts.
5. Execute `sfence.vma` and `fence.i` when modifying PMP or page tables across privilege transitions.

## 5. Verification Gate
- `riscv64-unknown-elf-gcc -march=rv64imac_zicsr_zifencei -mabi=lp64 -ffreestanding -nostdlib -Wall -Wextra -Werror`
