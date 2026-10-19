---
name: polya-invariant-extremal-problem-solving
id: ISS-186
token_budget: 800
chain_with: [knuth-asymptotic-cache-precision, induction-contradiction-coq-lean-proofs, feynman-first-principles-reduction]
description: "Pólya 4-step algorithmic & mathematical problem solving: extremal principle, monovariants/invariants, pigeonhole, dynamic programming state reduction, and duality."
---
# `polya-invariant-extremal-problem-solving` (ISS-186)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Pólya 4-step algorithmic & mathematical problem solving: extremal principle, monovariants/invariants, pigeonhole, dynamic programming state reduction, and duality.
- **Chain (`chain_with`)**: `knuth-asymptotic-cache-precision` (ISS-193) -> `induction-contradiction-coq-lean-proofs` (ISS-185) -> `feynman-first-principles-reduction` (ISS-181) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Pólya / Extremal-Invariance Law: When facing a hard novel problem, do not guess random code: (1) Characterize the exact input size $N$ and required complexity bound ($N \le 20 \implies O(2^N)$; $N \le 500 \implies O(N^3)$; $N \le 5000 \implies O(N^2)$; $N \le 2\cdot 10^5 \implies O(N \log N)$), (2) Solve small concrete instances ($N = 1, 2, 3, 4$) by hand to spot monovariants or monotonicity, and (3) Reduce to a canonical paradigm (Binary Search on Answer, Monotonic Stack/Queue, DP with Convex Hull/Divide-and-Conquer optimization, Min-Cut/Max-Flow duality, or Bitmask/Matroid greedy exchange).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Before coding a Greedy strategy, prove the Greedy Exchange Property (swapping an optimal choice with the greedy choice never worsens the objective); if the exchange proof fails, formulate a Dynamic Programming state instead.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Eliminate redundant DP state dimensions: if a state variable can be recovered deterministically from other dimensions (e.g., `step = i + j`), drop it immediately to save $O(N)$ memory and time.
2. Check whether a decision predicate `can_achieve(x)` is monotonic; if so, reduce optimization to Parametric Binary Search over the answer space.
3. When optimizing sums/products over all subarrays or tree paths, switch from 'enumerate all pairs' ($O(N^2)$) to 'Contribution to the Sum' (counting how many pairs each element $a_i$ dominates via Monotonic Stack in $O(N)$) or Centroid Decomposition ($O(N \log N)$).
4. Write a 15-line brute-force $O(2^N)$ or $O(N^3)$ oracle alongside the fast $O(N \log N)$ solution and stress-test both across `1,000` randomized small inputs (`N <= 12`).
5. Test degenerate inputs: $N=0, 1$, all equal elements, strictly sorted/reverse-sorted, disconnected components, and maximum 64-bit integer overflow bounds.

## 5. Verification Gate
- `python3 -c 'import random; ...'`
