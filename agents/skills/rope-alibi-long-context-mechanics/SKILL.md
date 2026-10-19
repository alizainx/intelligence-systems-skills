---
name: rope-alibi-long-context-mechanics
id: ISS-105
token_budget: 800
chain_with: [transformer-flash-attention-math, paged-attention-kv-cache-engine, fsdp-zero-3d-parallel-training]
description: "Rotary Position Embeddings (RoPE), YaRN/NTK-aware frequency scaling, Grouped-Query Attention (GQA/MLA), and ring/context-parallel long sequences."
---
# `rope-alibi-long-context-mechanics` (ISS-105)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Rotary Position Embeddings (RoPE), YaRN/NTK-aware frequency scaling, Grouped-Query Attention (GQA/MLA), and ring/context-parallel long sequences.
- **Chain (`chain_with`)**: `transformer-flash-attention-math` (ISS-104) -> `paged-attention-kv-cache-engine` (ISS-111) -> `fsdp-zero-3d-parallel-training` (ISS-115) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Su Relative-Phase Invariant: RoPE rotates 2D feature pairs $(x_{2m}, x_{2m+1})$ at position $p$ by angle $p \theta_m$ ($\theta_m = b^{-2m/d}$) so the inner product $\langle R_p q, R_k k \rangle = \text{Re}\left(\sum_m q_m k_m^* e^{i(p-k)\theta_m}\right)$ depends purely on relative distance $(p - k)$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Apply RoPE to Query ($Q$) and Key ($K$) tensors AFTER linear projection and BEFORE caching $K$ in the KV cache (never rotate Value $V$).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. When extending context length $L \to s L$, use NTK-by-parts / YaRN wavelength interpolation (never naive linear position downscaling $p/s$ without high-frequency preservation) and scale softmax temperature $\sqrt{1/t} \approx 0.1 \ln(s) + 1$.
2. In Grouped-Query Attention (`GQA` where $H_q = G \cdot H_{kv}$), broadcast KV heads cleanly without duplicating physical KV memory.
3. Pass explicit `position_ids` (`[B, T]`) rather than assuming `0..T-1` so left-padded batches, packed multi-document sequences, and KV-cached decoding steps receive exact positions.
4. Enforce cross-document attention masks in packed sequence training so tokens from document $A$ never attend to document $B$.
5. Verify relative-distance equivariance numerically: $\langle R_{p+\Delta} q, R_{k+\Delta} k \rangle == \langle R_p q, R_k k \rangle$.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
