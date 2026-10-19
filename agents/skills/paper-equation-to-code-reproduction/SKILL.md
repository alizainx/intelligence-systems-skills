---
name: paper-equation-to-code-reproduction
id: ISS-184
token_budget: 800
chain_with: [ablation-power-p-hacking-audit, feynman-first-principles-reduction, transformer-flash-attention-math]
description: "Scientific paper-to-code reproduction: equation-to-tensor shape verification, implicit hyperparameter uncovering, synthetic toy sanity checks, and ablation validation."
---
# `paper-equation-to-code-reproduction` (ISS-184)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Scientific paper-to-code reproduction: equation-to-tensor shape verification, implicit hyperparameter uncovering, synthetic toy sanity checks, and ablation validation.
- **Chain (`chain_with`)**: `ablation-power-p-hacking-audit` (ISS-190) -> `feynman-first-principles-reduction` (ISS-181) -> `transformer-flash-attention-math` (ISS-104) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Toy-Overfit & Dimensional-Audit Law: Before running a reproduced paper algorithm on a large dataset, verify that: (1) every equation's tensor dimensions, summation indices, and physical units balance, and (2) the implementation can memorize/converge to `~0.0` loss on a tiny `2-to-8` sample synthetic toy problem with analytical ground truth within `< 100` iterations.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Audit the gap between paper prose and reality: explicitly surface unstated normalization layers, gradient clipping, learning-rate warmup schedules, numerical epsilons ($\epsilon = 10^{-8}$), and initialization scales.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Write shape and finiteness assertions (`assert x.shape == (B, T, D) and torch.isfinite(x).all()`) at every equation boundary.
2. Verify custom analytical gradients or loss functions against numerical finite-difference gradients (`gradcheck`) on small double-precision (`FP64`) inputs.
3. Reproduce the paper's simplest baseline first and verify it matches the paper's reported baseline table before enabling the proposed novel terms.
4. Test each novel loss term or architectural module individually via a clean toggle flag (`use_term_a: bool`) to confirm its isolated contribution matches the paper's ablation claims.
5. Flag any irreproducible or statistically underpowered paper claims transparently as `PARTIALLY VERIFIED` or `UNSUPPORTED`.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
