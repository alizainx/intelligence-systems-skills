---
name: arm-cortex-m-baremetal-cmsis
id: ISS-066
token_budget: 800
chain_with: [stm32-dma-timer-peripherals, rtos-rma-edf-schedulability, c-systems-kernel]
description: "ARM Cortex-M0+/M4/M7/M33 bare-metal firmware, CMSIS-Core startup/linker scripts, NVIC priority grouping, MPU regions, and Fault handlers."
---
# `arm-cortex-m-baremetal-cmsis` (ISS-066)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ARM Cortex-M0+/M4/M7/M33 bare-metal firmware, CMSIS-Core startup/linker scripts, NVIC priority grouping, MPU regions, and Fault handlers.
- **Chain (`chain_with`)**: `stm32-dma-timer-peripherals` (ISS-067) -> `rtos-rma-edf-schedulability` (ISS-069) -> `c-systems-kernel` (ISS-001) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cortex-M Interrupt & Volatile-MMIO Law: Access every peripheral register exclusively through `volatile uint32_t *` CMSIS structs, bound every ISR to `< 5us` (`O(1)`, zero blocking), and configure `NVIC_SetPriorityGrouping` before enabling any IRQ.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Define explicit `.isr_vector`, `.text`, `.rodata` (`FLASH`), `.data` (`AT > FLASH`, copied in `Reset_Handler`), `.bss` (zeroed in `Reset_Handler`), and `.noinit` sections in the GNU LD linker script with a bottom-of-RAM stack guard.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Place the stack at the lowest SRAM address (or enable ARMv8-M `MSPLIM`/`PSPLIM` hardware stack-limit registers) so stack overflow triggers an immediate `HardFault`/`UsageFault` instead of silently corrupting `.bss`/`.data`.
2. Avoid Read-Modify-Write (`GPIOx->ODR |= bit`) races between main context and ISRs by writing atomic set/reset registers (`GPIOx->BSRR = bit`).
3. Issue `__DSB(); __ISB();` before returning from an ISR that clears a peripheral interrupt flag (`SR`) to prevent tail-chaining re-entry on Cortex-M7.
4. Enable `SCB->CCR |= SCB_CCR_DIV_0_TRP_Msk` and implement a diagnostic `HardFault_Handler` that captures stacked `R0-R3, R12, LR, PC, xPSR` and `SCB->CFSR`/`BFAR`.
5. Verify static FLASH/SRAM footprint (`arm-none-eabi-size`) and stack depth (`-fstack-usage`) on every build.

## 5. Verification Gate
- `arm-none-eabi-gcc -mcpu=cortex-m4 -mthumb -mfpu=fpv4-sp-d16 -mfloat-abi=hard -ffreestanding -nostdlib -Wall -Wextra -Werror -fstack-usage`
