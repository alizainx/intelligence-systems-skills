---
name: moe-routing-load-balancing
id: ISS-106
token_budget: 800
chain_with: [transformer-flash-attention-math, fsdp-zero-3d-parallel-training, triton-cutlass-fused-gpu-kernels]
description: "Sparse Mixture-of-Experts (MoE) top-k token routing, auxiliary-loss-free load balancing, capacity factors, and expert-parallel all-to-all dispatch."
---
# `moe-routing-load-balancing` (ISS-106)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Sparse Mixture-of-Experts (MoE) top-k token routing, auxiliary-loss-free load balancing, capacity factors, and expert-parallel all-to-all dispatch.
- **Chain (`chain_with`)**: `transformer-flash-attention-math` (ISS-104) -> `fsdp-zero-3d-parallel-training` (ISS-115) -> `triton-cutlass-fused-gpu-kernels` (ISS-116) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Expert-Capacity & Routing Conservation Law: Route each token $x$ to its top-$k$ experts ($g(x) = \text{TopK}(\text{softmax}(W_r x))$) while bounding per-expert token buffer capacity $C = \lceil \text{CF} \cdot (T \cdot k / E) \rceil$ and routing dropped overflow tokens directly through the residual connection.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Maintain balanced expert utilization via dynamic router bias terms (DeepSeek auxiliary-loss-free bias update $b_i \leftarrow b_i + \gamma \text{sign}(\bar{c} - c_i)$) or switch load-balancing loss $\alpha E \sum_{i=1}^E f_i P_i$.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Normalize top-$k$ gating weights ($\tilde{g}_i = g_i / (\sum_{j \in \text{TopK}} g_j + \epsilon)$) in `FP32` to prevent router logit instability.
2. Include a dedicated always-active Shared Expert alongside routed experts to capture common cross-domain representations.
3. Group tokens by destination expert index via an `argsort`/counting-sort permutation before launching batched grouped GEMM (`GroupedGemm`), then un-permute back to sequence order.
4. Pad expert token counts to hardware Tensor Core multiples (`8`, `16`, or `64`).
5. Verify that setting `capacity_factor = inf` matches exact unbatched per-token expert execution (`max_diff < 1e-5`).

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
