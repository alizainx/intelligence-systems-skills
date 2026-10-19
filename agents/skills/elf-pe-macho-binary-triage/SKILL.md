---
name: elf-pe-macho-binary-triage
id: ISS-081
token_budget: 800
chain_with: [x86-arm-riscv-isa-disassembly, elf-pe-macho-linker-relocations, malware-sandbox-memory-forensics]
description: "Static binary triage across ELF64, PE32+, and Mach-O: section entropy analysis, import/export reconstruction, packer detection, and mitigation audits."
---
# `elf-pe-macho-binary-triage` (ISS-081)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Static binary triage across ELF64, PE32+, and Mach-O: section entropy analysis, import/export reconstruction, packer detection, and mitigation audits.
- **Chain (`chain_with`)**: `x86-arm-riscv-isa-disassembly` (ISS-082) -> `elf-pe-macho-linker-relocations` (ISS-078) -> `malware-sandbox-memory-forensics` (ISS-090) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Header-vs-Segment Truth Law: Operating system loaders execute `PT_LOAD` Program Headers (ELF) / Section VA mappings (PE) / `LC_SEGMENT_64` (Mach-O), completely ignoring optional section header tables (`e_shoff`); therefore, always resolve virtual addresses (`VA -> file_offset`) via loader segments, never trusting stripped or spoofed section headers.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Perform rapid triage in a single pass: check file magic, architecture, PIE/ASLR, NX, Canary, RELRO/CFG mitigations, Shannon entropy per page ($H = -\sum p_i \log_2 p_i > 7.2$ bits/byte indicates encryption/compression), and imported API capabilities.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Validate every offset and size field in untrusted ELF/PE/Mach-O headers against actual file length (`offset <= file_len && size <= file_len - offset`) to prevent parser crashes on malformed binaries.
2. Reconstruct C++ vtables by locating `.rodata` arrays of function pointers cross-referenced by constructors (or RTTI `typeinfo` descriptors).
3. Identify statically linked library functions via byte-pattern signatures (FLIRT/Lumina hashes) and string-literal cross-references (`XREFs`).
4. Detect custom UPX/packer stubs by flagging `RWX` segments or entry points (`e_entry`) outside `.text` that jump into high-entropy or zero-sized (`p_memsz >> p_filesz`) segments.
5. Verify binary triage scripts deterministically with `readelf`, `objdump`, and Python `struct` bounds-checked parsers.

## 5. Verification Gate
- `readelf -h -l -d -s binary && objdump -f -p binary`
