---
name: diffusion-flow-matching-models
id: ISS-107
token_budget: 800
chain_with: [transformer-flash-attention-math, rk45-bdf-symplectic-pde-integrators, vision-language-multimodal-fusion]
description: "Score-based Diffusion (DDPM/DDIM/EDM) & Conditional Flow Matching (Rectified Flow), ODE/SDE solvers, SNR log-weighting, and Classifier-Free Guidance."
---
# `diffusion-flow-matching-models` (ISS-107)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Score-based Diffusion (DDPM/DDIM/EDM) & Conditional Flow Matching (Rectified Flow), ODE/SDE solvers, SNR log-weighting, and Classifier-Free Guidance.
- **Chain (`chain_with`)**: `transformer-flash-attention-math` (ISS-104) -> `rk45-bdf-symplectic-pde-integrators` (ISS-172) -> `vision-language-multimodal-fusion` (ISS-108) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lipman/Karras Probability-Flow ODE Law: Parameterize straight-line optimal transport paths $x_t = (1 - t)x_0 + t x_1$ ($t \in [0, 1]$) with velocity field $v_\theta(x_t, t) \approx x_1 - x_0$ so inference integrates an ordinary differential equation $dx_t = v_\theta(x_t, t)\,dt$ via Heun/RK2 in `10-25` steps.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Train with logit-normal timestep sampling and Min-SNR-$\gamma$ loss weighting ($\min(\text{SNR}(t), \gamma) / \text{SNR}(t)$) to prevent high-SNR noise levels from dominating gradient updates.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Compute noise schedules ($\alpha_t, \sigma_t$ where $\alpha_t^2 + \sigma_t^2 = 1$) in `FP64`/`FP32` and clamp $\sigma_t \ge 10^{-5}$ to avoid $1/\sigma_t$ division blowup at $t \to 0$.
2. Apply Classifier-Free Guidance ($\hat{v} = v_{\text{uncond}} + w (v_{\text{cond}} - v_{\text{uncond}})$) with dynamic norm rescaling to prevent high-guidance saturation artifacts.
3. Maintain an Exponential Moving Average (`EMA`, $\beta = 0.9999$) of model weights exclusively for evaluation and sampling.
4. Use Zero-Terminal SNR schedules when generating full-dynamic-range outputs so $t=1$ is pure Gaussian noise.
5. Verify solver convergence by checking that halving step size $\Delta t$ reduces trajectory integration error at the expected $O(\Delta t^p)$ order.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
