---
name: systemverilog-uvm-assertions
id: ISS-048
token_budget: 800
chain_with: [verilog-rtl-synthesis, vhdl-deterministic-rtl, z3-angr-symbolic-concolic-execution]
description: "IEEE 1800-2017 SystemVerilog RTL (`always_ff`, `always_comb`, `logic`), SVA concurrent assertions, AXI4/valid-ready skid buffers, and UVM."
---
# `systemverilog-uvm-assertions` (ISS-048)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: IEEE 1800-2017 SystemVerilog RTL (`always_ff`, `always_comb`, `logic`), SVA concurrent assertions, AXI4/valid-ready skid buffers, and UVM.
- **Chain (`chain_with`)**: `verilog-rtl-synthesis` (ISS-047) -> `vhdl-deterministic-rtl` (ISS-049) -> `z3-angr-symbolic-concolic-execution` (ISS-088) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- SystemVerilog Synthesizable-Intent Law: Replace legacy `always` with `always_ff @(posedge clk)`, `always_comb`, and `always_latch`, use 4-state `logic` with explicit `typedef enum logic [W-1:0]`, and attach SVA properties (`assert property`) to every handshake.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Implement valid/ready pipeline stages with zero-combinational-path skid buffers so `o_ready` is registered or decouples downstream timing paths.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Write AXI/stream protocol invariants as concurrent SVA properties: `assert property (@(posedge clk) disable iff (!rst_n) valid && !ready |=> $stable(data) && valid);`.
2. Use `unique case` or `priority case` with explicit `default:` recovery to safe `IDLE`/`FAULT` states.
3. Use packed structs (`typedef struct packed { ... }`) and `interface` modports (`modport master`, `modport slave`) to eliminate port-list wiring bugs.
4. Verify multi-clock FIFO pointers using Gray-code single-bit transition assertions (`$countones(gray_q ^ $past(gray_q)) <= 1`).
5. Run Verilator lint and formal BMC/k-induction (`sby`) before synthesis.

## 5. Verification Gate
- `verilator --sv --lint-only -Wall -Wpedantic`
