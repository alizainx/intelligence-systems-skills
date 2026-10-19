---
name: cauchy-von-mises-fea-solid-mechanics
id: ISS-179
token_budget: 800
chain_with: [navier-stokes-conjugate-heat-transfer, svd-qr-cholesky-conditioned-linalg, rk45-bdf-symplectic-pde-integrators]
description: "Solid mechanics & Finite Element Analysis (FEA): 3D Cauchy stress tensor invariants, von Mises/Tresca yield safety factors, Euler column buckling, and mesh convergence."
---
# `cauchy-von-mises-fea-solid-mechanics` (ISS-179)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Solid mechanics & Finite Element Analysis (FEA): 3D Cauchy stress tensor invariants, von Mises/Tresca yield safety factors, Euler column buckling, and mesh convergence.
- **Chain (`chain_with`)**: `navier-stokes-conjugate-heat-transfer` (ISS-180) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `rk45-bdf-symplectic-pde-integrators` (ISS-172) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Frame-Invariant Stress & Rigid-Body Constraint Law: Compute yield safety factors for ductile metals from the coordinate-frame-invariant von Mises equivalent stress $\sigma_{\text{vm}} = \sqrt{3 J_2} = \sqrt{\frac{1}{2}\left[(\sigma_{xx}-\sigma_{yy})^2 + (\sigma_{yy}-\sigma_{zz})^2 + (\sigma_{zz}-\sigma_{xx})^2 + 6(\tau_{xy}^2 + \tau_{yz}^2 + \tau_{zx}^2)\right]}$ ($n_{\text{yield}} = S_y / \sigma_{\text{vm}}$), and constrain all 6 rigid-body modes (3 translations + 3 rotations in 3D) before assembling and solving the global stiffness matrix $K u = f$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Audit element Jacobian determinants $\det J_e(\xi_g) > 0$ at every Gauss quadrature point and verify zero internal force equilibrium residual ($\sum F_{\text{applied}} + \sum R_{\text{reaction}} = 0,\; \sum M = 0$).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never rely on linear static stress alone for slender compression members ($\lambda = L_{\text{eff}} / r_g$): check Euler-Johnson Column Buckling ($P_{\text{cr}} = \frac{\pi^2 E I_{\min}}{(K L)^2}$ for $\lambda \ge \lambda_c = \sqrt{2\pi^2 E / S_y}$, or Johnson parabolic buckling for intermediate columns) with buckling safety factor $n_{\text{buckling}} \ge 2.5$.
2. For cyclic/vibratory loading, apply Stress Concentration Factors ($K_f = 1 + q(K_t - 1)$) and evaluate Modified Goodman / Soderberg fatigue life ($rac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n_{\text{fatigue}}}$).
3. Prevent Volumetric Locking in nearly incompressible elastomers ($\nu \to 0.5$) and Shear Locking in thin bending beams by using quadratic elements (`C3D20`/`Tet10`), selective reduced integration ($\bar{B}$ method), or mixed $u\text{-}p$ formulations.
4. Distinguish true material stress peaks from non-physical mathematical stress singularities at sharp $90^\circ$ re-entrant corners or point loads (model realistic fillet radii $r$).
5. Perform a 3-level mesh $h$-refinement study ($h, h/2, h/4$) outside singular points until displacement/energy norms converge within `< 2%`.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
