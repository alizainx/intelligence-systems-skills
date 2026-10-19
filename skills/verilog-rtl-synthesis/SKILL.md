---
name: verilog-rtl-synthesis
id: ISS-047
token_budget: 700
chain_with: [systemverilog-uvm-assertions, vhdl-deterministic-rtl, arm-cortex-m-baremetal-cmsis]
description: "IEEE 1364-2005 synthesizable Verilog RTL, non-blocking (`<=`) sequential vs blocking (`=`) combinational rules, and CDC synchronizers."
---
# `verilog-rtl-synthesis` (ISS-047)

## 1. First-Principles Invariant
- Cummings Non-Blocking Assignment Law: Use non-blocking assignments (`<=`) in `always @(posedge clk)` sequential blocks and blocking assignments (`=`) in `always @(*)` combinational blocks; never mix them or assign the same reg from two `always` blocks.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Initialize every combinational `always @(*)` block with default output assignments at the top (`next_state = state; out = 1'b0;`) so inferred latches are structurally impossible.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Begin every file with `` `default_nettype none `` (and restore `` `default_nettype wire `` at EOF) so misspelled wire names fail compilation immediately.
2. Synchronize single-bit Clock-Domain Crossing (CDC) signals through a 2-stage flip-flop synchronizer (`(* ASYNC_REG = "TRUE" *)`) and multi-bit buses via Gray-coded async FIFOs.
3. Include `default:` branches in every `case` statement without using unsafe `full_case`/`parallel_case` synthesis pragmas.
4. Match bit widths explicitly on all comparisons, concatenations, and ternary assignments (`0` lint warnings under `verilator --lint-only -Wall`).
5. Reset all control-path flip-flops deterministically via synchronous or synchronized-deassertion reset.

## 4. Verification Gate
- `verilator --lint-only -Wall -Werror-WIDTH -Werror-LATCH`
