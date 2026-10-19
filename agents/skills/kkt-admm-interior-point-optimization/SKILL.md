---
name: kkt-admm-interior-point-optimization
id: ISS-173
token_budget: 800
chain_with: [svd-qr-cholesky-conditioned-linalg, linear-nonlinear-mpc-qp-solvers, scp-ipopt-trajectory-optimization]
description: "Convex & Non-Convex Optimization: KKT optimality conditions, L-BFGS, Primal-Dual Interior Point, ADMM operator splitting, and Branch-and-Bound MILP."
---
# `kkt-admm-interior-point-optimization` (ISS-173)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Convex & Non-Convex Optimization: KKT optimality conditions, L-BFGS, Primal-Dual Interior Point, ADMM operator splitting, and Branch-and-Bound MILP.
- **Chain (`chain_with`)**: `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `linear-nonlinear-mpc-qp-solvers` (ISS-153) -> `scp-ipopt-trajectory-optimization` (ISS-150) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Boyd KKT & Slater Duality Law: Verify convex problem structure (DCP rules: convex objective, inequality constraints $g_i(x) \le 0$ convex, equality constraints $h_j(x) = 0$ affine) and certify any candidate optimum $(x^*, \lambda^*, \nu^*)$ against all four Karush-Kuhn-Tucker (`KKT`) tolerances: (1) Primal feasibility $\|g(x^*)_+\|_\infty,\; \|h(x^*)\|_\infty \le \epsilon_{\text{pri}}$, (2) Dual feasibility $\min_i \lambda_i^* \ge -\epsilon_{\text{dual}}$, (3) Complementary slackness $|\lambda_i^* g_i(x^*)| \le \epsilon_{\text{comp}}$, and (4) Stationarity $\|\nabla f(x^*) + \sum \lambda_i^* \nabla g_i(x^*) + \sum \nu_j^* \nabla h_j(x^*)\|_\infty \le \epsilon_{\text{stat}}$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Equilibrate (Ruiz diagonal scaling $D_r A D_c$) constraint matrices before solving and dynamically adapt ADMM penalty $\rho$ whenever primal residual $\|r^k\|_2 > 10 \|s^k\|_2$ (dual residual) or vice versa.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Verify analytical gradients $\nabla f(x)$ and Hessians $\nabla^2 f(x)$ against complex-step ($\frac{\text{Im}\,f(x + i h e_j)}{h}$, zero subtraction cancellation!) or central finite differences (`< 1e-7`) before running any solver.
2. In L-BFGS quasi-Newton updates, update the inverse-Hessian history pair $(s_k, y_k)$ ONLY when the curvature condition $s_k^T y_k > 10^{-8} \|s_k\|_2 \|y_k\|_2$ holds (enforced via Wolfe line search).
3. In Primal-Dual Interior Point methods, compute the maximum fraction-to-the-boundary step lengths $\alpha_{\text{pri}}, \alpha_{\text{dual}} \in (0, 1]$ (`tau = 0.995`) so slack variables $s > 0$ and duals $\lambda > 0$ remain strictly interior.
4. Detect and report `INFEASIBLE` (via Farkas certificate $A^T y = 0, b^T y < 0$) and `UNBOUNDED` states explicitly rather than returning non-converged iterates.
5. Log objective value, primal/dual residuals, duality gap, and iteration count on completion.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
