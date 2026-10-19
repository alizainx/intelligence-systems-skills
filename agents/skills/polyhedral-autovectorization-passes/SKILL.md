---
name: polyhedral-autovectorization-passes
id: ISS-076
token_budget: 800
chain_with: [dataflow-alias-loop-optimizations, roofline-ilp-simd-optimization, cuda-cpp-warp-tensor]
description: "Loop dependence analysis (Banerjee/Omega tests), Polyhedral affine scheduling (Pluto/ISL), cache tiling, SLP/Loop Auto-Vectorization, and SIMD lowering."
---
# `polyhedral-autovectorization-passes` (ISS-076)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Loop dependence analysis (Banerjee/Omega tests), Polyhedral affine scheduling (Pluto/ISL), cache tiling, SLP/Loop Auto-Vectorization, and SIMD lowering.
- **Chain (`chain_with`)**: `dataflow-alias-loop-optimizations` (ISS-075) -> `roofline-ilp-simd-optimization` (ISS-199) -> `cuda-cpp-warp-tensor` (ISS-044) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lexicographic Dependence Preservation Law: An affine schedule transformation $T(\vec{i})$ is legal iff for every data dependence $\vec{i} \prec \vec{j}$ (RAW, WAR, WAW), the transformed timestamp satisfies $T(\vec{j}) - T(\vec{i}) \succ \vec{0}$ lexicographically.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Apply Loop Interchange, Skewing, and 2D/3D Cache Tiling (`tile_size` chosen so active working tiles fit inside $L_1 = 32\text{ KiB}$ and $L_2 = 512\text{ KiB}$) before vectorizing the innermost stride-1 loop.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Emit runtime pointer-aliasing guards (`ptr_a + len <= ptr_b || ptr_b + len <= ptr_a`) when vectorizing loops without `restrict` annotations.
2. Handle non-multiple loop trip counts via masked tail predicates (AVX-512/SVE/RVV) or a clean scalar epilogue loop.
3. Vectorize reductions (`sum += a[i]`) using associative SIMD accumulator vectors (`vsum0..3`) reduced horizontally ONLY after the loop body.
4. Verify that loop-carried distance vectors $d$ satisfy $d = 0$ or $d \ge \text{VF}$ (Vectorization Factor) before emitting wide SIMD stores.
5. Compare scalar vs vectorized outputs bit-for-bit (or within $\epsilon \le n \cdot u$ for FP reductions) across prime and boundary trip counts (`0, 1, 7, 15, 16, 17, 1023`).

## 5. Verification Gate
- `gcc -O3 -ftree-vectorize -fopt-info-vec-optimized -Wall -Wextra -Werror`
