---
name: scp-ipopt-trajectory-optimization
id: ISS-150
token_budget: 800
chain_with: [minimum-snap-jerk-spline-generation, linear-nonlinear-mpc-qp-solvers, kkt-admm-interior-point-optimization]
description: "Direct collocation (Hermite-Simpson / Trapezoidal), Sequential Convex Programming (SCP), trust-region + virtual control slack, and warm-started NLP."
---
# `scp-ipopt-trajectory-optimization` (ISS-150)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Direct collocation (Hermite-Simpson / Trapezoidal), Sequential Convex Programming (SCP), trust-region + virtual control slack, and warm-started NLP.
- **Chain (`chain_with`)**: `minimum-snap-jerk-spline-generation` (ISS-149) -> `linear-nonlinear-mpc-qp-solvers` (ISS-153) -> `kkt-admm-interior-point-optimization` (ISS-173) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Sequential Convexification & Exact-Penalty Law: Linearize nonlinear dynamics $x_{k+1} = f(x_k, u_k)$ and non-convex obstacle keep-out zones ($d(x_k) \ge d_{\min} \implies d(\bar{x}_k) + \nabla d(\bar{x}_k)^T (x_k - \bar{x}_k) + s_k \ge d_{\min}, s_k \ge 0$) inside a trust region $\|x - \bar{x}\|_\infty \le \Delta^{(i)}$ with heavily penalized virtual slack variables ($w_{\nu} \|\nu_k\|_1$) so every convex subproblem is strictly feasible.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Update trust-region radii $\Delta^{(i)}$ via the ratio $\rho = \frac{J_{\text{actual}}(\bar{z}) - J_{\text{actual}}(z^*)}{J_{\text{actual}}(\bar{z}) - J_{\text{model}}(z^*)}$: accept step and expand $\Delta$ if $\rho > \eta_1$, or reject and shrink $\Delta$ if linearization accuracy degrades.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Scale state and control variables to $\mathcal{O}(1)$ dimensionless units ($\tilde{x} = D_x^{-1} x, \tilde{u} = D_u^{-1} u$) before calling the QP/SOCP/NLP solver to keep KKT matrix conditioning $\kappa < 10^6$.
2. Use Hermite-Simpson third-order collocation defect constraints rather than first-order Euler discretization to achieve high accuracy with fewer knot points $N$.
3. Warm-start the initial reference trajectory $\bar{x}_{0:N}$ from Hybrid A* or RRT* so the solver starts inside the correct homotopy class (left vs right of obstacles).
4. Declare convergence ONLY when virtual control defects vanish ($\|\nu\|_\infty < 10^{-6}$), obstacle slacks vanish ($\|s\|_\infty < 10^{-6}$), AND trust-region step size $\|z^* - \bar{z}\|_\infty < \epsilon_{\text{tol}}$.
5. Verify final optimized trajectories by forward-integrating the true nonlinear continuous ODE with RK45.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
