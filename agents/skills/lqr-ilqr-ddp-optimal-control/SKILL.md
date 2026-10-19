---
name: lqr-ilqr-ddp-optimal-control
id: ISS-152
token_budget: 800
chain_with: [linear-nonlinear-mpc-qp-solvers, pid-cascade-antiwindup-loops, ackermann-bicycle-tire-dynamics]
description: "Discrete-time LQR (DARE Riccati solver), LQG, Iterative LQR (iLQR) & Differential Dynamic Programming (DDP) with backtracking line search."
---
# `lqr-ilqr-ddp-optimal-control` (ISS-152)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Discrete-time LQR (DARE Riccati solver), LQG, Iterative LQR (iLQR) & Differential Dynamic Programming (DDP) with backtracking line search.
- **Chain (`chain_with`)**: `linear-nonlinear-mpc-qp-solvers` (ISS-153) -> `pid-cascade-antiwindup-loops` (ISS-151) -> `ackermann-bicycle-tire-dynamics` (ISS-156) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Kalman Stabilizability-Detectability & Riccati Law: Verify that $(A, B)$ is stabilizable and $(A, Q^{1/2})$ is detectable ($Q = Q^T \succeq 0, R = R^T \succ 0$) before solving the Discrete Algebraic Riccati Equation $P = Q + A^T P A - A^T P B (R + B^T P B)^{-1} B^T P A$, and verify that every eigenvalue of the closed-loop matrix $A_{\text{cl}} = A - B K$ lies strictly inside the unit circle ($\max_i |\lambda_i(A - B K)| < 1.0$).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In nonlinear iLQR/DDP, regularize the backward-pass action-value Hessian $Q_{uu, k} + \mu I \succ 0$ via Levenberg-Marquardt damping and apply an Armijo backtracking line search $\alpha \in \{1, 0.5, 0.25, \dots\}$ on the forward rollout: $u_k^{\text{new}} = \bar{u}_k + \alpha k_k + K_k (x_k^{\text{new}} - \bar{x}_k)$.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Discretize continuous linear systems $(\dot{x} = A_c x + B_c u)$ using exact Zero-Order Hold matrix exponential (`[A_d, B_d; 0, I] = expm([A_c, B_c; 0, 0] * dt)`) rather than unstable forward Euler $I + A_c \Delta t$.
2. Scale state and control cost weights via Bryson's Rule ($Q_{ii} = (x_{i,\max})^{-2},\; R_{jj} = (u_{j,\max})^{-2}$) as the physically grounded starting baseline.
3. Augment the state with an integral-error state $z_{k+1} = z_k + (r_k - C x_k) T_s$ (`LQI`) to eliminate steady-state tracking offsets under constant external disturbances.
4. Handle box control bounds $u_{\min} \le u_k \le u_{\max}$ directly inside the backward pass (`Box-QP` active-set clamping of $k_k$ and zeroing clamped rows of $K_k$).
5. Verify monotonic cost decrease $J(x^{\text{new}}, u^{\text{new}}) < J(\bar{x}, \bar{u})$ across every accepted iLQR iteration.

## 5. Verification Gate
- `python3 -c 'import numpy as np, scipy.linalg; ...'`
