---
name: can-fd-spi-i2c-automotive-bus
id: ISS-070
token_budget: 800
chain_with: [stm32-dma-timer-peripherals, adas-sotif-odd-monitoring, iso26262-asil-fmea-fault-watchdogs]
description: "Automotive & embedded deterministic fieldbuses (CAN 2.0B / CAN-FD, SPI DMA, I2C bus-recovery, J1939/UDS/DroneCAN, and CRC/E2E protection)."
---
# `can-fd-spi-i2c-automotive-bus` (ISS-070)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Automotive & embedded deterministic fieldbuses (CAN 2.0B / CAN-FD, SPI DMA, I2C bus-recovery, J1939/UDS/DroneCAN, and CRC/E2E protection).
- **Chain (`chain_with`)**: `stm32-dma-timer-peripherals` (ISS-067) -> `adas-sotif-odd-monitoring` (ISS-140) -> `iso26262-asil-fmea-fault-watchdogs` (ISS-160) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- AUTOSAR E2E Frame Integrity Law: Every safety-critical control or sensor frame on CAN/CAN-FD/SPI must carry an End-to-End (E2E) protection header containing: (1) an 8-bit/16-bit CRC over Data-ID + payload, (2) a monotonic 4-bit/8-bit Alive Counter (`seq`), and (3) a strict receiver timeout deadline.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Order CAN arbitration IDs by deadline criticality (lowest numerical 11-bit/29-bit ID = highest dominant bus priority) and bound bus utilization strictly `< 70%` under peak burst load.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Implement I2C stuck-bus recovery: if `SDA` is held low by a reset slave, bit-bang 9 `SCL` clock pulses followed by a `STOP` condition before re-initializing the I2C peripheral.
2. Manage SPI chip-select (`CS_N`) setups and hold times deterministically around full-duplex TX+RX DMA transfers, discarding RX overrun flags cleanly.
3. Reject stale, duplicated (`delta_seq == 0`), or jumped (`delta_seq > max_delta`) E2E frames and transition actuators to a safe torque-off/limp state if timeout expires.
4. Decode DBC packed signals using explicit endianness (Intel little-endian vs Motorola big-endian), two's-complement sign extension, and `physical = raw * scale + offset`.
5. Handle CAN Bus-Off (`BOFF`) state via bounded exponential recovery rather than tight interrupt-storm resets.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
