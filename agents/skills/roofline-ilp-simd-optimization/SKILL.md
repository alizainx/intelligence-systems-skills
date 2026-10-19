---
name: roofline-ilp-simd-optimization
id: ISS-199
token_budget: 800
chain_with: [knuth-asymptotic-cache-precision, polyhedral-autovectorization-passes, cuda-cpp-warp-tensor]
description: "Hardware-sympathetic performance engineering: Williams Roofline Model (Arithmetic Intensity $\text{AI} = \text{FLOPs}/\text{Bytes}$), ILP superscalar unrolling, SIMD, and L1/L2 cache blocking."
---
# `roofline-ilp-simd-optimization` (ISS-199)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Hardware-sympathetic performance engineering: Williams Roofline Model (Arithmetic Intensity $\text{AI} = \text{FLOPs}/\text{Bytes}$), ILP superscalar unrolling, SIMD, and L1/L2 cache blocking.
- **Chain (`chain_with`)**: `knuth-asymptotic-cache-precision` (ISS-193) -> `polyhedral-autovectorization-passes` (ISS-076) -> `cuda-cpp-warp-tensor` (ISS-044) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Williams Roofline & Measure-Before-Optimizing Law: Compute the kernel's Arithmetic Intensity $I = \frac{W\text{ (FLOPs or Ops)}}{Q\text{ (DRAM Bytes Transferred)}}$ and compare against the hardware ridge point $I_{\text{ridge}} = \frac{\pi_{\text{peak FLOP/s}}}{\beta_{\text{peak GB/s}}}$: if $I < I_{\text{ridge}}$ (Memory-Bound), SIMD/ILP alone cannot speed up the kernel until you reduce memory traffic via AoS-to-SoA layout packing, loop fusion, or cache tiling; if $I > I_{\text{ridge}}$ (Compute-Bound), break serial dependency chains to expose Instruction-Level Parallelism (`4x` independent accumulators) and SIMD vectorization.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Break loop-carried latency chains (`sum += a[i]` stalls on FP addition latency of `3-4` cycles) into `4` or `8` independent vector accumulators (`sum0, sum1, sum2, sum3`) so superscalar execution ports stay 100% saturated.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Pack hot struct fields accessed together into the same `64-byte` cache line (`Structure of Arrays` `SoA` or hot/cold struct splitting) and order struct members from largest alignment (`8B`) to smallest (`1B`) to eliminate padding holes.
2. Align contiguous numerical buffers to `64-byte` boundaries (`aligned_alloc(64, size)`) and annotate non-aliasing pointers with `restrict` (`__restrict__`).
3. Avoid virtual method dispatch, heap allocations, string formatting, and system calls inside inner loops.
4. Benchmark with warmup iterations, pinned CPU frequency/affinity, and compiler optimization barriers (`asm volatile("" : "+r"(val))`) so dead-code elimination never fakes a `0 ns` benchmark.
5. Verify that optimized kernels produce bit-identical (or within proven $\epsilon$ tolerance) results against the simple reference baseline.

## 5. Verification Gate
- `gcc -O3 -march=native -Wall -Wextra -Werror`
