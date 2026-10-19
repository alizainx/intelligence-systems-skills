---
name: triton-cutlass-fused-gpu-kernels
id: ISS-116
token_budget: 800
chain_with: [cuda-cpp-warp-tensor, transformer-flash-attention-math, roofline-ilp-simd-optimization]
description: "OpenAI Triton & CUTLASS fused GPU kernels (fused RMSNorm, Cross-Entropy, SwiGLU, RoPE, FlashDecoding), SRAM tiling, and autotuning."
---
# `triton-cutlass-fused-gpu-kernels` (ISS-116)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: OpenAI Triton & CUTLASS fused GPU kernels (fused RMSNorm, Cross-Entropy, SwiGLU, RoPE, FlashDecoding), SRAM tiling, and autotuning.
- **Chain (`chain_with`)**: `cuda-cpp-warp-tensor` (ISS-044) -> `transformer-flash-attention-math` (ISS-104) -> `roofline-ilp-simd-optimization` (ISS-199) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- HBM-to-SRAM Fusion Law: Memory-bound elementwise and reduction ops (RMSNorm, RoPE, Softmax, SwiGLU, Cross-Entropy over `128k+` vocab) must fuse intermediate reads/writes inside GPU registers/SRAM in a single kernel launch rather than materializing intermediate tensors to HBM.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Tile memory loads in Triton using power-of-two `BLOCK_SIZE` blocks with explicit boundary masks (`tl.load(ptr + offsets, mask=offsets < n_cols, other=0.0)`) and `@triton.autotune` over `(BLOCK_M, BLOCK_N, num_warps, num_stages)`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Always pass `mask=...` and `other=...` (`0.0` for sums, `-float('inf')` for max reductions) on `tl.load`/`tl.store` when tensor dimensions are not guaranteed multiples of `BLOCK_SIZE`.
2. Compute reductions (`sum`, `max`, variance, log-sum-exp) in `tl.float32` even when inputs/outputs are `tl.float16` or `tl.bfloat16`.
3. In fused Cross-Entropy (`Online LogSumExp` over vocab chunks), compute logits and gradients block-by-block in SRAM so the `[B*T, Vocab]` logit tensor is never materialized in VRAM.
4. Use 2D block pointers (`tl.make_block_ptr`) or TMA descriptors on Hopper (`sm_90`) for asynchronous warp-specialized tile prefetching.
5. Benchmark achieved memory bandwidth (`GB/s`) and TFLOP/s against the hardware Roofline peak and verify `torch.testing.assert_close` against PyTorch eager reference.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
