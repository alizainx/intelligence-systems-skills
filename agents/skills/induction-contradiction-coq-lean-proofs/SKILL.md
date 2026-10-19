---
name: induction-contradiction-coq-lean-proofs
id: ISS-185
token_budget: 800
chain_with: [spark-formal-verification, z3-angr-symbolic-concolic-execution, polya-invariant-extremal-problem-solving]
description: "Mathematical proof engineering & formal verification (Lean 4 / Coq / Z3 / SymPy): structural induction, loop invariants, contradiction, and counterexample search."
---
# `induction-contradiction-coq-lean-proofs` (ISS-185)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Mathematical proof engineering & formal verification (Lean 4 / Coq / Z3 / SymPy): structural induction, loop invariants, contradiction, and counterexample search.
- **Chain (`chain_with`)**: `spark-formal-verification` (ISS-009) -> `z3-angr-symbolic-concolic-execution` (ISS-088) -> `polya-invariant-extremal-problem-solving` (ISS-186) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Dual Proof-and-Counterexample Law: Never attempt to prove a mathematical or algorithmic conjecture without simultaneously running a mechanized small-scope counterexample search (`N = 0, 1, 2, -1`, degenerate graphs, non-commutative matrices, `Z3`/`Hypothesis` property test); if a proof step requires an unstated assumption, either surface that precondition explicitly or construct the exact counterexample that falsifies the claim.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Structure every inductive or iterative proof around an explicit **Invariant** $I(k)$ (preserved across transitions $I(k) \land B(k) \implies I(k+1)$) and a strictly decreasing well-founded **Variant** $V(k) \in \mathbb{N}$ ($V(k+1) < V(k)$) proving termination.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check base cases exhaustively, especially empty sets ($n = 0$), singletons ($n = 1$), and boundary indices where $k-1$ or $k+1$ wraps.
2. When proving floating-point or numerical bounds, never apply real-number $(\mathbb{R})$ associativity or distributivity directly; use IEEE 754 standard model $\text{fl}(a \circ b) = (a \circ b)(1 + \delta),\; |\delta| \le u$.
3. Verify algebraic identities, series expansions, and symbolic integrals programmatically using `sympy.simplify(lhs - rhs) == 0`.
4. Ensure bijective or equivalence proofs ($A \iff B$) prove both directions ($A \implies B$ and $B \implies A$) explicitly without circular reasoning.
5. Encode finite-state or bitvector lemmas into `Z3` / Lean 4 tactics to obtain machine-checked certainty.

## 5. Verification Gate
- `python3 -c 'import sympy as sp; ...'`
