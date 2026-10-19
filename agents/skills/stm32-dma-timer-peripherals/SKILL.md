---
name: stm32-dma-timer-peripherals
id: ISS-067
token_budget: 800
chain_with: [arm-cortex-m-baremetal-cmsis, can-fd-spi-i2c-automotive-bus, pid-cascade-antiwindup-loops]
description: "STM32 / MCU circular DMA double-buffering (HT/TC interrupts + UART IDLE), Cortex-M7 D-Cache maintenance, advanced PWM timers, and watchdog safety."
---
# `stm32-dma-timer-peripherals` (ISS-067)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: STM32 / MCU circular DMA double-buffering (HT/TC interrupts + UART IDLE), Cortex-M7 D-Cache maintenance, advanced PWM timers, and watchdog safety.
- **Chain (`chain_with`)**: `arm-cortex-m-baremetal-cmsis` (ISS-066) -> `can-fd-spi-i2c-automotive-bus` (ISS-070) -> `pid-cascade-antiwindup-loops` (ISS-151) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Cortex-M7 DMA Cache-Coherency Law:DMA controllers bypass the CPU L1 Data Cache; therefore, TX DMA buffers in cacheable SRAM must call `SCB_CleanDCache_by_Addr(aligned_32B_ptr, aligned_32B_len)` BEFORE starting DMA, and RX DMA buffers must call `SCB_InvalidateDCache_by_Addr` AFTER DMA completion (or reside in a non-cacheable MPU SRAM region).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Receive variable-length high-baudrate UART/SPI streams via Circular DMA combining Half-Transfer (`HT`), Transfer-Complete (`TC`), and UART `IDLE`-line interrupts into a lock-free ring buffer.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Align all DMA buffers on Cortex-M7 to `32-byte` cache-line boundaries (`__attribute__((aligned(32)))`) with sizes padded to multiples of `32 bytes` so cache invalidation never clobbers adjacent variables.
2. Configure timer Complementary PWM channels with hardware Dead-Time Insertion (`BDTR.DTG`) and Break-Input (`BKIN`) fault shutoff for H-bridge/BLDC power stages.
3. Feed the Independent Watchdog (`IWDG`) only from a supervisory health task after verifying all critical control/sensor heartbeat counters have incremented.
4. Guard every peripheral clock enable (`RCC->APB1ENR |= ...`) with a dummy readback (`(void)RCC->APB1ENR;`) before writing peripheral registers.
5. Handle DMA FIFO Error (`FEIF`) and Transfer Error (`TEIF`) flags explicitly with safe actuator shutdown.

## 5. Verification Gate
- `arm-none-eabi-gcc -std=c11 -O2 -Wall -Wextra -Werror`
