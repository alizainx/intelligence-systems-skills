---
name: speculative-decoding-medusa-draft
id: ISS-112
token_budget: 800
chain_with: [paged-attention-kv-cache-engine, structured-grammar-constrained-decoding, triton-cutlass-fused-gpu-kernels]
description: "Lossless Speculative Decoding (Draft-Target rejection sampling), EAGLE/Medusa multi-head drafting, and n-gram prompt lookup acceleration."
---
# `speculative-decoding-medusa-draft` (ISS-112)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Lossless Speculative Decoding (Draft-Target rejection sampling), EAGLE/Medusa multi-head drafting, and n-gram prompt lookup acceleration.
- **Chain (`chain_with`)**: `paged-attention-kv-cache-engine` (ISS-111) -> `structured-grammar-constrained-decoding` (ISS-119) -> `triton-cutlass-fused-gpu-kernels` (ISS-116) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Leviathan/Chen Lossless Rejection-Sampling Law: Given draft distribution $q(x)$ and target distribution $p(x)$ over $\gamma$ drafted tokens, accept draft token $x_i$ with probability $\min\left(1, \frac{p(x_i)}{q(x_i)}\right)$, and on the first rejection at step $i$, sample a replacement token from the adjusted residual distribution $p'(x) = \text{norm}(\max(0, p(x) - q(x)))$ so the output distribution is mathematically 100% identical to sampling from $p(x)$ alone.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Verify all $\gamma$ drafted tokens (or tree-attention candidate branches) in a SINGLE parallel target-model forward pass using a custom tree causal attention mask.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In greedy decoding ($T = 0$), accept drafted tokens up to the first mismatch (`argmax p(x_i) != x_i`) and emit `argmax p(x_i)` at the mismatch position (+1 bonus token when all $\gamma$ match, yielding `1 .. gamma + 1` tokens per step).
2. Rewind both the target model AND draft model KV-cache sequence lengths (`kv_len = accepted_len`) immediately after the verification step.
3. Guard division $p(x_i) / q(x_i)$ against $q(x_i) = 0$ and clamp residual probabilities $\max(0, p - q)$ before normalizing in `FP32`.
4. Dynamically adapt lookahead length $\gamma \in [1, 8]$ based on the moving-average acceptance rate $\alpha$ so low-acceptance domains never waste FLOPs.
5. Verify exact distributional equivalence against standalone target decoding on deterministic seed tests.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
