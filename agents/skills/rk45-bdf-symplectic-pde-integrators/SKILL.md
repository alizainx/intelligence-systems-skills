---
name: rk45-bdf-symplectic-pde-integrators
id: ISS-172
token_budget: 800
chain_with: [svd-qr-cholesky-conditioned-linalg, cauchy-von-mises-fea-solid-mechanics, navier-stokes-conjugate-heat-transfer]
description: "Ordinary & Partial Differential Equation solvers: Dormand-Prince RK45 adaptive step control, implicit BDF/Radau stiff solvers, symplectic Hamiltonian integrators, and CFL."
---
# `rk45-bdf-symplectic-pde-integrators` (ISS-172)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Ordinary & Partial Differential Equation solvers: Dormand-Prince RK45 adaptive step control, implicit BDF/Radau stiff solvers, symplectic Hamiltonian integrators, and CFL.
- **Chain (`chain_with`)**: `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `cauchy-von-mises-fea-solid-mechanics` (ISS-179) -> `navier-stokes-conjugate-heat-transfer` (ISS-180) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Courant-Friedrichs-Lewy (CFL) & Stiffness-Separation Law: Explicit Runge-Kutta integrators (`RK45`) are conditionally stable ($|1 + z + z^2/2 + z^3/6 + z^4/24| \le 1$ where $z = h \lambda$); when Jacobian stiffness ratio $\max|\text{Re}\,\lambda_i| / \min|\text{Re}\,\lambda_i| \gg 10^3$ or diffusive PDE steps require $\Delta t \propto \Delta x^2$, switch immediately to $A$-stable / $L$-stable implicit integrators (`BDF`, `Radau IIA`, `Crank-Nicolson` / `IMEX`) solved via Newton-Krylov.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- For conservative Hamiltonian mechanical/orbital systems ($\dot{q} = \partial H/\partial p,\; \dot{p} = -\partial H/\partial q$), use Störmer-Verlet (Velocity Verlet) or 4th-order Forest-Ruth Symplectic Integrators so phase-space volume is preserved exactly ($\det \frac{\partial(q_{n+1}, p_{n+1})}{\partial(q_n, p_n)} = 1$) and energy error oscillates boundedly with zero secular drift.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Control adaptive step size $h_{\text{new}} = h \cdot \text{clamp}\left(0.9 \cdot \text{err}^{-1/(p+1)}, 0.2, 5.0\right)$ using mixed absolute-relative error norm $\text{err} = \sqrt{\frac{1}{n}\sum_i \left(\frac{|y_i - \hat{y}_i|}{\text{atol}_i + \text{rtol} \max(|y_i|, |\hat{y}_i|)}\right)^2} \le 1$.
2. Enforce the hyperbolic CFL stability bound $\text{CFL} = \frac{|c| \Delta t}{\Delta x} \le C_{\max}$ and use Upwind / WENO / Riemann flux limiters (`minmod`, `superbee`) around shock discontinuities to prevent Gibbs oscillations.
3. Verify conservation invariants (total mass $\int \rho\,dV$, momentum, energy $H(q, p)$) at every output step.
4. Perform Richardson Extrapolation grid-convergence verification (`dt`, `dt/2`, `dt/4`) to confirm empirical convergence order $p = \log_2\frac{\|y_{h} - y_{h/2}\|}{\|y_{h/2} - y_{h/4}\|}$.
5. Check all boundary conditions (Dirichlet, Neumann, Robin, Periodic) for corner compatibility.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
