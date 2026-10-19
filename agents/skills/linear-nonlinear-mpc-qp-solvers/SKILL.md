---
name: linear-nonlinear-mpc-qp-solvers
id: ISS-153
token_budget: 800
chain_with: [lqr-ilqr-ddp-optimal-control, control-barrier-functions-qp-shield, kkt-admm-interior-point-optimization]
description: "Model Predictive Control (Linear QP-MPC & Real-Time Iteration Nonlinear MPC), terminal Lyapunov invariant sets ($P_N = P_{\text{DARE}}$), and soft-constraint slack."
---
# `linear-nonlinear-mpc-qp-solvers` (ISS-153)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Model Predictive Control (Linear QP-MPC & Real-Time Iteration Nonlinear MPC), terminal Lyapunov invariant sets ($P_N = P_{\text{DARE}}$), and soft-constraint slack.
- **Chain (`chain_with`)**: `lqr-ilqr-ddp-optimal-control` (ISS-152) -> `control-barrier-functions-qp-shield` (ISS-159) -> `kkt-admm-interior-point-optimization` (ISS-173) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Mayne-Rawlings Recursive-Feasibility & Terminal-Cost Law: Set the terminal cost weight $P_N$ to the infinite-horizon DARE Riccati solution of $(A, B, Q, R)$ (making $V_f(x_N) = x_N^T P_N x_N$ a valid control Lyapunov function on the terminal set) and soften state/corridor constraints with heavily penalized non-negative slack variables ($x_{\min} - \epsilon_k \le x_k \le x_{\max} + \epsilon_k,\; \epsilon_k \ge 0,\; \rho_1 \|\epsilon_k\|_1 + \rho_2 \|\epsilon_k\|_2^2$) while keeping actuator physical limits $u_{\min} \le u_k \le u_{\max}$ strictly hard.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Shift the previous optimal control sequence by 1 step ($\tilde{u}_{0:N-2} = u_{1:N-1}^*,\; \tilde{u}_{N-1} = -K_{\text{LQR}} \tilde{x}_{N-1}$) to warm-start active-set / ADMM (`OSQP`) solvers in `< 1 ms`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Formulate rate constraints ($|\Delta u_k| = |u_k - u_{k-1}| \le \Delta u_{\max} T_s$, where $u_{-1} = u_{\text{applied, prev}}$) to respect physical steering/throttle actuator bandwidth and prevent control chattering.
2. Compensate computational latency $\tau_{\text{solve}}$ by forward-simulating the current measured state $x(t_0)$ over the committed control buffer to $x(t_0 + \tau_{\text{solve}})$ and solving the MPC starting at $t_0 + \tau_{\text{solve}}$.
3. Check solver return status on EVERY cycle: if `status != SOLVED` or iteration cap is reached, apply the shifted warm-start fallback $u_1^*$ (or LQR backup controller) rather than reading uninitialized/diverged vectors.
4. Use sparse banded KKT formulations (`O(N (n_x + n_u)^3)`) instead of dense $O(N^3)$ condensing when horizon $N > 15$.
5. Verify closed-loop stability, constraint satisfaction, and worst-case solve time across disturbed Monte Carlo rollouts.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
