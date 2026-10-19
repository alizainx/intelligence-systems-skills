---
name: spark-formal-verification
id: ISS-009
token_budget: 800
chain_with: [ada-high-integrity, induction-contradiction-coq-lean-proofs, control-barrier-functions-qp-shield]
description: "SPARK Ada deductive verification (`SPARK_Mode => On`), AoRTE absence proofs, loop invariants, and Silver/Gold functional correctness."
---
# `spark-formal-verification` (ISS-009)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: SPARK Ada deductive verification (`SPARK_Mode => On`), AoRTE absence proofs, loop invariants, and Silver/Gold functional correctness.
- **Chain (`chain_with`)**: `ada-high-integrity` (ISS-008) -> `induction-contradiction-coq-lean-proofs` (ISS-185) -> `control-barrier-functions-qp-shield` (ISS-159) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Dijkstra/Hoare Weakest-Precondition Law: Prove Absence of Run-Time Errors (`AoRTE`: zero division-by-zero, overflow, or range/index violation) statically via `gnatprove` before execution.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Annotate every package and subprogram with `with SPARK_Mode => On`, explicit `Global => (...)`, `Depends => (...)` flow contracts, and complete `Post` conditions.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Write `pragma Loop_Invariant (...)` and `pragma Loop_Variant (Decreases => ...)` inside every loop so SMT provers (CVC5/Z3/Alt-Ergo) discharge termination and inductive safety.
2. Use `Ghost` functions and lemmas (`with Ghost`) to guide nonlinear arithmetic proofs without adding runtime code.
3. Isolate hardware/FFI boundaries into thin `SPARK_Mode => Off` wrapper bodies with verified `Post` assumptions.
4. Prevent aliasing by adhering strictly to SPARK single-writer borrow ownership rules on mutable parameters.
5. Verify flow analysis (`--mode=flow`) before running full SMT proof (`--mode=prove --level=2`).

## 5. Verification Gate
- `gnatprove -P project.gpr --mode=all --level=2 --warnings=error`
