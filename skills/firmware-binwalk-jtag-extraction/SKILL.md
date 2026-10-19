---
name: firmware-binwalk-jtag-extraction
id: ISS-085
token_budget: 700
chain_with: [arm-cortex-m-baremetal-cmsis, elf-pe-macho-binary-triage, riscv-privileged-csr-firmware]
description: "Embedded firmware extraction (SquashFS, UBIFS, JFFS2, U-Boot uImage/FIT, raw MCU flash), base-address recovery, SVD register mapping, and QEMU emulation."
---
# `firmware-binwalk-jtag-extraction` (ISS-085)

## 1. First-Principles Invariant
- Vector-Table & Literal-Pool Base-Address Law: Recover the exact load base address of raw flat binary firmware (`bin`) by aligning the ARM/RISC-V exception vector table entries, pointer-table targets, and string-literal cross-references (`LDR Rn, [PC, #imm]` literal pools) to the address offset that maximizes valid in-range code/string pointers.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Overlay vendor CMSIS-SVD peripheral register maps (`0x40000000..0x5FFFFFFF` on Cortex-M) immediately after setting the base address so MMIO accesses resolve to semantic UART/SPI/DMA/Flash registers.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Validate filesystem magic headers (`hsqs` SquashFS, `0x27051956` U-Boot uImage, `0xd00dfeed` Flattened Device Tree) and verify CRC/hash trailers before extracting nested partitions.
2. Never follow symlinks pointing outside the extraction directory (`path traversal` defense when unpacking untrusted SquashFS/tar/cpio firmware archives).
3. Identify RTOS task creation tables (FreeRTOS `xTaskCreate`, VxWorks `taskSpawn`, Zephyr `_k_thread_list`) to locate all independent execution entry points.
4. Stub blocking MMIO hardware-ready loops (`while (!(USART->SR & TXE))`) in Unicorn/QEMU rehosting harnesses so firmware progresses past peripheral init.
5. Audit extracted Linux-based IoT rootfs images for hardcoded keys, setuid binaries, and unsafe CGI/IPC sockets.

## 4. Verification Gate
- `python3 -c 'import struct, zlib; ...'`
