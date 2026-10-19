---
name: mechanistic-interpretability-sae
id: ISS-110
token_budget: 800
chain_with: [transformer-flash-attention-math, ablation-power-p-hacking-audit, llm-eval-harnesses-contamination-audit]
description: "Mechanistic interpretability, residual-stream activation patching, Sparse Autoencoders (TopK/JumpReLU SAEs), steering vectors, and circuit tracing."
---
# `mechanistic-interpretability-sae` (ISS-110)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Mechanistic interpretability, residual-stream activation patching, Sparse Autoencoders (TopK/JumpReLU SAEs), steering vectors, and circuit tracing.
- **Chain (`chain_with`)**: `transformer-flash-attention-math` (ISS-104) -> `ablation-power-p-hacking-audit` (ISS-190) -> `llm-eval-harnesses-contamination-audit` (ISS-120) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Elhage Superposition & Linear-Representation Law: Decompose polysemantic residual-stream activations $x \in \mathbb{R}^d$ into sparse monosemantic dictionary features $f = \text{TopK}(W_{\text{enc}}(x - b_{\text{pre}}) + b_{\text{enc}}) \in \mathbb{R}^M$ ($M \gg d$, $L_0 = k$) such that $\hat{x} = W_{\text{dec}} f + b_{\text{pre}}$ minimizes reconstruction MSE AND downstream KL divergence when spliced into the forward pass.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Constrain decoder columns to unit norm ($\|W_{\text{dec}}[:, i]\|_2 = 1$) and project out gradient components parallel to $W_{\text{dec}}[:, i]$ after each optimizer step.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Measure SAE faithfulness not just by Variance Explained ($R^2$), but by CE/KL Loss Recovered when replacing the true activation $x$ with $\hat{x}$ during a live model forward pass.
2. Prevent Dead Latents by tracking feature firing frequencies over $10^6$ tokens and applying an auxiliary TopK reconstruction loss (`AuxK`) on the residual error $e = x - \hat{x}$ using the top-$k_{\text{aux}}$ dead latents.
3. Verify causal circuit hypotheses via Activation Patching (denoising/noising interventions between clean $x_{\text{clean}}$ and corrupted $x_{\text{corr}}$ runs) rather than correlational attention maps.
4. Remove hooks (`handle.remove()`) inside a `try ... finally` block so residual-stream interventions never leak across evaluation calls.
5. Validate steering vectors across negative control prompts to verify specificity without coherence collapse.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
