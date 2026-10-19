---
name: elf-pe-macho-linker-relocations
id: ISS-078
token_budget: 800
chain_with: [musl-glibc-relibc-elf-abi, elf-pe-macho-binary-triage, graph-coloring-linear-scan-regalloc]
description: "ELF64/PE32+/Mach-O object emission, section merging, symbol resolution, PC-relative/GOT/PLT relocation patching, and DWARF v5 debug info."
---
# `elf-pe-macho-linker-relocations` (ISS-078)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ELF64/PE32+/Mach-O object emission, section merging, symbol resolution, PC-relative/GOT/PLT relocation patching, and DWARF v5 debug info.
- **Chain (`chain_with`)**: `musl-glibc-relibc-elf-abi` (ISS-063) -> `elf-pe-macho-binary-triage` (ISS-081) -> `graph-coloring-linear-scan-regalloc` (ISS-077) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Relocation Range & W^X Segment Law: Every relocation (`R_X86_64_PC32`, `R_AARCH64_CALL26`, `R_RISCV_JAL`) must verify that the signed displacement $S + A - P$ fits within the instruction's bitfield width (`[-2^{31}, 2^{31}-1]` for PC32) or redirect through a range-extension veneer/PLT stub, and linker output segments (`PT_LOAD`) must never combine `PF_W` and `PF_X`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Align `PT_LOAD` segment file offsets (`p_offset`) and virtual addresses (`p_vaddr`) to be congruent modulo page size (`p_offset % 0x1000 == p_vaddr % 0x1000`) so the OS kernel can `mmap` segments directly.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Resolve global symbols deterministically: `Strong > Weak > Archive-Lazy`, flagging duplicate strong definitions immediately as fatal linker errors.
2. Place `.init_array`, `.fini_array`, `.dynamic`, and `.got` inside a `PT_GNU_RELRO` segment so the dynamic loader marks them read-only (`mprotect(..., PROT_READ)`) before `main()`.
3. Emit valid `.eh_frame` / `.eh_frame_hdr` Call Frame Information (CFI) and DWARF `.debug_line` state machines so stack unwinders and debuggers map every instruction address to `file:line`.
4. Support garbage collection of unused sections (`--gc-sections`) via mark-sweep reachability starting from `_start` and `.init_array` roots.
5. Validate emitted binaries via `readelf -a`, `objdump -dr`, and direct execution.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror && readelf -a`
