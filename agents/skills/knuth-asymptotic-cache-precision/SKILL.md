---
name: knuth-asymptotic-cache-precision
id: ISS-193
token_budget: 800
chain_with: [roofline-ilp-simd-optimization, polya-invariant-extremal-problem-solving, svd-qr-cholesky-conditioned-linalg]
description: "Donald Knuth algorithmic & numerical precision: exact asymptotic + constant-factor analysis, cache-oblivious/cache-conscious data layouts, and branchless kernels."
---
# `knuth-asymptotic-cache-precision` (ISS-193)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Donald Knuth algorithmic & numerical precision: exact asymptotic + constant-factor analysis, cache-oblivious/cache-conscious data layouts, and branchless kernels.
- **Chain (`chain_with`)**: `roofline-ilp-simd-optimization` (ISS-199) -> `polya-invariant-extremal-problem-solving` (ISS-186) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Knuth Asymptotic & Mechanical-Sympathy Law: Bound every algorithm by both its worst-case asymptotic growth $T(N)$ AND its cache-line transfer complexity $Q(N, M, B)$ ($B = 64\text{ B}$ cache line, $M = L_1/L_2$ capacity): an $O(N)$ pointer-chasing linked-list traversal that triggers $N$ L3/DRAM cache misses ($\approx 70\text{ ns}$ each) is $20\times$ slower than a contiguous flat-array scan or B-tree ($B$-element nodes) that streams at hardware prefetcher bandwidth.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Eliminate unpredictable data-dependent branches inside inner loops (`50/50` branch misprediction penalty $\approx 15-20$ CPU cycles) using branchless arithmetic/CMOV (`val = cond ? a : b`), bitmasks, or radix/counting bucket partitioning.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Replace hash-table allocations on small fixed key domains (`<= 256` or dense integer IDs) with direct flat lookup tables (`array[id]`) for true $O(1)$ zero-collision access.
2. Choose algorithms by exact crossover threshold $N_0$: e.g., use Insertion Sort for subarray leaves $N \le 24$ inside Quicksort/Timsort, and linear SIMD scan for $N \le 32$ before Binary Search.
3. Precompute loop-invariant divisions via reciprocal multiplication (`magic multiplier + shift` or `inv_dt = 1.0 / dt`) outside the inner loop.
4. Prove loop termination and absence of off-by-one indexing using half-open intervals `[lo, hi)` (`len = hi - lo`, midpoint `mid = lo + ((hi - lo) >> 1)` — zero `lo + hi` overflow!).
5. Verify algorithmic invariants across boundary sizes $N \in \{0, 1, 2, 2^k-1, 2^k, 2^k+1\}$.

## 5. Verification Gate
- `gcc -O3 -march=native -Wall -Wextra -Werror`
