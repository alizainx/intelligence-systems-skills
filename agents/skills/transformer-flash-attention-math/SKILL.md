---
name: transformer-flash-attention-math
id: ISS-104
token_budget: 800
chain_with: [rope-alibi-long-context-mechanics, paged-attention-kv-cache-engine, triton-cutlass-fused-gpu-kernels]
description: "Causal Scaled Dot-Product & FlashAttention online softmax tiling, Pre-LN RMSNorm residual streams, SwiGLU FFN, and numerical overflow safety."
---
# `transformer-flash-attention-math` (ISS-104)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Causal Scaled Dot-Product & FlashAttention online softmax tiling, Pre-LN RMSNorm residual streams, SwiGLU FFN, and numerical overflow safety.
- **Chain (`chain_with`)**: `rope-alibi-long-context-mechanics` (ISS-105) -> `paged-attention-kv-cache-engine` (ISS-111) -> `triton-cutlass-fused-gpu-kernels` (ISS-116) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Dao/Milakov Online-Softmax Invariant: Compute exact attention $\text{softmax}(QK^T / \sqrt{d_k} + M)V$ in SRAM tiles without materializing the $O(N^2)$ matrix by maintaining running block maximum $m_{\text{new}} = \max(m_{\text{old}}, \tilde{m})$, rescaling accumulator $O_{\text{new}} = e^{m_{\text{old}} - m_{\text{new}}} O_{\text{old}} + e^{\tilde{S} - m_{\text{new}}} V_j$, and normalizing once at the end.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Scale query-key logits by $1/\sqrt{d_k}$ BEFORE masking, apply causal masks by setting future entries $j > i$ to `-inf` (`-1e9` in FP16 or `-torch.inf` with safe all-masked row guards), and compute softmax reductions in `FP32`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use Pre-Norm residual topology ($x_{l+1} = x_l + f_l(\text{RMSNorm}(x_l))$) with residual projection initialization scaled by $1/\sqrt{2 N_{\text{layers}}}$ for stable deep gradient flow.
2. Guard against `NaN` propagation when an entire attention row is masked (`all(-inf)`) by clamping or masking post-softmax outputs.
3. Verify autoregressive causal invariance: changing input tokens at positions $t > k$ must produce bit-identical logits at positions $\le k$ (`max_abs_diff == 0.0`).
4. Dimension-check tensor shapes explicitly (`[B, H, T, D_h]`) at every reshape/transpose boundary.
5. Validate tiled FlashAttention outputs against reference FP64 attention (`atol <= 1e-5` in FP32, `1e-3` in BF16/FP16).

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
