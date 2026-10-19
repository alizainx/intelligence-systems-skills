---
name: ssa-construction-dominance-frontier
id: ISS-074
token_budget: 800
chain_with: [dataflow-alias-loop-optimizations, wasm-llvm-ir-lowering, ssa-lifting-type-reconstruction]
description: "CFG construction, Lengauer-Tarjan / Cooper-Harvey-Kennedy Dominator Trees, Dominance Frontiers, Cytron/Braun minimal SSA (`phi` placement), and CSSA."
---
# `ssa-construction-dominance-frontier` (ISS-074)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: CFG construction, Lengauer-Tarjan / Cooper-Harvey-Kennedy Dominator Trees, Dominance Frontiers, Cytron/Braun minimal SSA (`phi` placement), and CSSA.
- **Chain (`chain_with`)**: `dataflow-alias-loop-optimizations` (ISS-075) -> `wasm-llvm-ir-lowering` (ISS-050) -> `ssa-lifting-type-reconstruction` (ISS-083) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Strict SSA Dominance Invariant: Every SSA value definition $d$ strictly dominates every instruction use $u$, and for every `phi` operand $(v_i, B_i)$ in block $B$, $v_i$ dominates the end of predecessor block $B_i$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Construct minimal pruned SSA by computing Dominance Frontiers ($DF(X)$) and placing `phi` nodes only for variables that are live-in at the frontier block (`Braun et al.` on-the-fly SSA or Cytron worklist).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Before lowering out of SSA (`phi` elimination), split Critical Edges (edges from a block with `>1` successors to a block with `>1` predecessors) and resolve parallel copy cycles (the 'Lost-Copy' and 'Swap' problems) using a temporary register.
2. Run an automated IR verifier pass (`verify_ssa(cfg)`) after EVERY transformation pass to assert dominance, single assignment, and type consistency.
3. Keep predecessor lists on basic blocks synchronized (`pred_idx`) with `phi` incoming value arrays whenever CFG edges are redirected or deleted.
4. Identify natural loops reliably via back-edges $u \to h$ where header $h$ dominates tail $u$.
5. Verify equivalence between source CFG and SSA-lowered CFG via abstract interpreter execution.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
