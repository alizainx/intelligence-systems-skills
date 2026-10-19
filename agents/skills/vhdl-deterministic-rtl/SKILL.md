---
name: vhdl-deterministic-rtl
id: ISS-049
token_budget: 800
chain_with: [verilog-rtl-synthesis, systemverilog-uvm-assertions, spark-formal-verification]
description: "IEEE 1076-2008 VHDL synthesizable RTL, `ieee.numeric_std` (`unsigned`/`signed`), single-process/two-process FSMs, and generic packages."
---
# `vhdl-deterministic-rtl` (ISS-049)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: IEEE 1076-2008 VHDL synthesizable RTL, `ieee.numeric_std` (`unsigned`/`signed`), single-process/two-process FSMs, and generic packages.
- **Chain (`chain_with`)**: `verilog-rtl-synthesis` (ISS-047) -> `systemverilog-uvm-assertions` (ISS-048) -> `spark-formal-verification` (ISS-009) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- VHDL Strong-Typing & `numeric_std` Law: Use `ieee.std_logic_1164` and `ieee.numeric_std` exclusively (ban non-standard `std_logic_arith` and `std_logic_unsigned`); represent ports as `std_logic`/`std_logic_vector` and internal arithmetic as `unsigned`/`signed`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use VHDL-2008 `process(all)` for combinational logic with default signal assignments at the process top to prevent unintended latch inference.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never use `integer` without an explicit range constraint (`signal cnt : natural range 0 to MAX_COUNT - 1;`), as unconstrained `integer` synthesizes to 32 flip-flops.
2. Resize operands explicitly BEFORE addition/subtraction (`resize(a, W+1) + resize(b, W+1)`) so carry/overflow bits are never silently truncated.
3. Cover `when others =>` in every `case` statement to handle `'X'`, `'U'`, and `'Z'` simulation metavalues safely.
4. Qualify clock edges strictly with `if rising_edge(clk) then` (never `clk'event and clk = '1'`).
5. Analyze and elaborate cleanly with GHDL (`ghdl -a --std=08 -Werror`).

## 5. Verification Gate
- `ghdl -a --std=08 -Wall -Werror design.vhd`
