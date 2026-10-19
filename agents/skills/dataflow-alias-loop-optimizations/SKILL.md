---
name: dataflow-alias-loop-optimizations
id: ISS-075
token_budget: 800
chain_with: [ssa-construction-dominance-frontier, polyhedral-autovectorization-passes, translation-validation-self-hosting]
description: "Compiler optimization passes: SCCP (Sparse Conditional Constant Propagation), GVN, LICM, Inlining, Dead-Code Elimination, and Alias Analysis."
---
# `dataflow-alias-loop-optimizations` (ISS-075)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Compiler optimization passes: SCCP (Sparse Conditional Constant Propagation), GVN, LICM, Inlining, Dead-Code Elimination, and Alias Analysis.
- **Chain (`chain_with`)**: `ssa-construction-dominance-frontier` (ISS-074) -> `polyhedral-autovectorization-passes` (ISS-076) -> `translation-validation-self-hosting` (ISS-080) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Monotone Lattice Fixpoint Law: Formulate dataflow analyses (Constant Propagation, Range Analysis, Liveness) over a finite-height monotone semilattice $(L, \sqcap, \top, \bot)$ so Wegman-Zadeck Sparse Conditional Constant Propagation (`SCCP`) converges in $O(E + V)$ worklist steps.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Order canonical pass pipelines as `SimplifyCFG -> SROA/Mem2Reg -> Inlining -> InstCombine -> SCCP -> GVN -> LICM -> ADCE` so each pass exposes canonical opportunities for the next.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In Loop-Invariant Code Motion (`LICM`), hoist a side-effect-free instruction out of a loop ONLY if it dominates all loop exits OR is guaranteed safe to speculate (never hoist potentially trapping integer division `x / y` or unvalidated pointer loads).
2. Respect strict memory alias barriers: a store `*p = v` invalidates cached loads `*q` unless `NoAlias(p, q)` is proven by base-object provenance or type/offset disjointness.
3. Preserve IEEE 754 floating-point semantics: never fold `x - x -> 0.0`, `x * 0.0 -> 0.0`, or reassociate `(a + b) + c` unless fast-math flags (`nnan`, `nsz`, `reassoc`) are explicitly present.
4. Bound inlining heuristics with call-site cost budgets and recursion cycle guards.
5. Verify every optimization pass with Translation Validation (`Alive2`-style SMT equivalence checking).

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
