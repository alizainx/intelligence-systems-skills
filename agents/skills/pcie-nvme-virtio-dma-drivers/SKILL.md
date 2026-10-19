---
name: pcie-nvme-virtio-dma-drivers
id: ISS-056
token_budget: 800
chain_with: [interrupt-safe-lockfree-rcu, virtual-memory-cow-slab, stm32-dma-timer-peripherals]
description: "PCIe BAR MMIO & MSI-X interrupts, NVMe Submission/Completion queue pairs, VirtIO split/packed rings, and IOMMU DMA coherency."
---
# `pcie-nvme-virtio-dma-drivers` (ISS-056)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: PCIe BAR MMIO & MSI-X interrupts, NVMe Submission/Completion queue pairs, VirtIO split/packed rings, and IOMMU DMA coherency.
- **Chain (`chain_with`)**: `interrupt-safe-lockfree-rcu` (ISS-057) -> `virtual-memory-cow-slab` (ISS-053) -> `stm32-dma-timer-peripherals` (ISS-067) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- DMA Ownership & Memory-Barrier Law: Once a descriptor is handed to hardware (`doorbell` MMIO write), the CPU must not read or write the DMA buffer until the hardware completion ring sets the phase bit AND the driver issues a DMA read barrier (`dma_rmb()` / `dma_unmap_single`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Write descriptor payload fields first, issue a store-release memory barrier (`dma_wmb()`), update the queue tail index, and write the PCIe BAR doorbell register last.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never pass virtual kernel pointers (`kmalloc`/`vmalloc`) directly to PCIe devices; translate via IOMMU DMA mapping (`dma_map_single`/`dma_alloc_coherent`).
2. Keep MSI-X top-half interrupt handlers minimal (acknowledge/mask interrupt, schedule NAPI/bottom-half poll, return `IRQ_HANDLED` in `< 2us`).
3. Bound every MMIO status-register polling loop with a strict microsecond timeout (`readl_poll_timeout`) so wedged hardware cannot hang the CPU.
4. Check PCIe surprise-removal (`readl(addr) == 0xffffffffU`) before trusting MMIO status bits.
5. Align NVMe Submission (`64B`) and Completion (`16B`) queues to `4 KiB` physical page boundaries.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
