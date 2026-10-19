---
name: wasm-llvm-ir-lowering
id: ISS-050
token_budget: 800
chain_with: [ssa-construction-dominance-frontier, dataflow-alias-loop-optimizations, rust-ownership-nostd]
description: "WebAssembly (Wasm Core 2.0 / WASI) linear memory safety and LLVM IR SSA (`getelementptr inbounds`, `phi`, Dominance, and `opt -passes=verify`)."
---
# `wasm-llvm-ir-lowering` (ISS-050)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: WebAssembly (Wasm Core 2.0 / WASI) linear memory safety and LLVM IR SSA (`getelementptr inbounds`, `phi`, Dominance, and `opt -passes=verify`).
- **Chain (`chain_with`)**: `ssa-construction-dominance-frontier` (ISS-074) -> `dataflow-alias-loop-optimizations` (ISS-075) -> `rust-ownership-nostd` (ISS-003) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- SSA Dominance & Linear-Memory Law: Every LLVM IR SSA register `%v` is assigned exactly once and its definition strictly dominates all uses (or merges via top-of-block `phi` nodes); every Wasm linear memory access (`i32.load`/`i32.store`) stays within page bounds (`64 KiB` multiples).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Place all mutable LLVM stack slots (`alloca`) in the function `entry:` block so `mem2reg` (`sroa`) promotes them to pure SSA registers in `O(N)`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Every LLVM basic block must terminate with exactly one terminator instruction (`ret`, `br`, `switch`, `unreachable`) and zero instructions after it.
2. Attach `nsw`/`nuw`/`inbounds` poison flags only when arithmetic/pointer bounds are mathematically guaranteed by language semantics.
3. In Wasm FFI, pass explicit `(ptr: i32, len: i32)` pairs and validate `ptr >= 0 && len >= 0 && ptr + len <= memory.size * 65536` before reading.
4. Match indirect call signatures in Wasm (`call_indirect (type $t)`) to prevent runtime trap exploits.
5. Verify emitted LLVM IR via `opt -passes=verify -S` and Wasm modules via `wasm-validate`.

## 5. Verification Gate
- `opt -passes=verify -S module.ll && wasm-validate module.wasm`
