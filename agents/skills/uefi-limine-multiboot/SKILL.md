---
name: uefi-limine-multiboot
id: ISS-052
token_budget: 800
chain_with: [virtual-memory-cow-slab, multi-arch-hal-bringup, x86-64-avx-assembly]
description: "UEFI PE32+ boot applications, Limine/Multiboot2 protocols, Higher-Half Direct Map (HHDM) 4/5-level paging setup, and ACPI/MADT/FDT parsing."
---
# `uefi-limine-multiboot` (ISS-052)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: UEFI PE32+ boot applications, Limine/Multiboot2 protocols, Higher-Half Direct Map (HHDM) 4/5-level paging setup, and ACPI/MADT/FDT parsing.
- **Chain (`chain_with`)**: `virtual-memory-cow-slab` (ISS-053) -> `multi-arch-hal-bringup` (ISS-058) -> `x86-64-avx-assembly` (ISS-005) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Higher-Half Kernel Boot Invariant: Map physical memory cleanly at the Higher-Half Direct Map (`HHDM`, e.g., `0xffff800000000000`) and kernel text/rodata/data at `0xffffffff80000000` with strict section permissions (`RX`, `R`, `RW+NX`) before jumping to `kernel_main`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Retry `ExitBootServices(ImageHandle, MapKey)` in a loop if `GetMemoryMap` invalidates `MapKey`, and freeze the sanitized physical memory map immediately after exit.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Exclude `EfiBootServicesCode/Data` regions until after `ExitBootServices` completes, and never touch `EfiRuntimeServices*` or `ACPI NVS` frames in the physical allocator.
2. Enable `CR0.WP` (Write Protect) and `IA32_EFER.NXE` (No-Execute Enable) before installing higher-half page tables.
3. Validate ACPI RSDP/XSDT/MADT table checksums (`sum(bytes) mod 256 == 0`) before parsing APIC/GIC interrupt controllers.
4. Pass a single immutable `boot_info_t` struct (HHDM offset, memory map, framebuffer, RSDP, initramfs) to architecture-independent kernel init.
5. Test boot images deterministically under QEMU (`qemu-system-x86_64 -bios OVMF.fd -no-reboot -d int,cpu_reset`).

## 5. Verification Gate
- `ld.lld -nostdlib -z max-page-size=0x1000 --no-wx-segments`
