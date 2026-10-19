---
name: navier-stokes-conjugate-heat-transfer
id: ISS-180
token_budget: 800
chain_with: [cauchy-von-mises-fea-solid-mechanics, rk45-bdf-symplectic-pde-integrators, svd-qr-cholesky-conditioned-linalg]
description: "Fluid dynamics & heat transfer: Reynolds/Nusselt/Prandtl dimensionless scaling, Darcy-Weisbach pipe networks, SIMPLE/PISO incompressible CFD, and thermal networks."
---
# `navier-stokes-conjugate-heat-transfer` (ISS-180)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Fluid dynamics & heat transfer: Reynolds/Nusselt/Prandtl dimensionless scaling, Darcy-Weisbach pipe networks, SIMPLE/PISO incompressible CFD, and thermal networks.
- **Chain (`chain_with`)**: `cauchy-von-mises-fea-solid-mechanics` (ISS-179) -> `rk45-bdf-symplectic-pde-integrators` (ISS-172) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Control-Volume Conservation & View-Factor Reciprocity Law: Every finite-volume fluid/thermal solver must conserve mass ($\sum_{\text{faces}} \dot{m}_f = 0$) and energy ($\sum Q_{\text{in}} - \sum Q_{\text{out}} + Q_{\text{gen}} = m c_p \frac{dT}{dt}$) across every cell and global boundary to machine tolerance; for radiative heat transfer ($q_{ij} = \varepsilon \sigma A_i F_{ij}(T_i^4 - T_j^4)$ with $T$ strictly in **Kelvin**), view factors must satisfy Reciprocity ($A_i F_{ij} = A_j F_{ji}$) and Enclosure Closure ($\sum_j F_{ij} = 1$).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Determine flow regime via Reynolds number $\text{Re} = \frac{\rho V D_h}{\mu}$ (laminar $\text{Re} < 2300 \implies f = 64/\text{Re}$; turbulent $\text{Re} > 4000 \implies$ Colebrook-White / Haaland friction factor $f$) before selecting pressure-drop or Nusselt ($\text{Nu} = h D_h / k$) correlations.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. In Lumped-Capacitance transient thermal analysis ($T(t) = T_\infty + (T_0 - T_\infty)e^{-t / (R_{th} C_{th})}$), verify first that the Biot Number satisfies $\text{Bi} = \frac{h L_c}{k_{\text{solid}}} < 0.1$; if $\text{Bi} \ge 0.1$, internal conduction gradients are significant and require multi-node spatial discretization.
2. In Heat Exchangers, compute heat transfer via the Log-Mean Temperature Difference ($\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}$, using the arithmetic mean limit when $|\Delta T_1 - \Delta T_2| / \Delta T_1 < 10^{-4}$) or the $\varepsilon\text{-NTU}$ method.
3. Check Pump Net Positive Suction Head ($\text{NPSH}_A = \frac{P_{\text{tank}} - P_{\text{vapor}}(T)}{\rho g} + z_s - h_{f,\text{suction}} \ge \text{NPSH}_R + 1.0\text{ m}$) to prevent cavitation erosion.
4. In turbulent CFD, verify near-wall grid sizing ($y^+ = \frac{y u_\tau}{\nu} \le 1.0$ for low-Re resolved boundary layers or $30 \le y^+ \le 300$ for wall functions).
5. Assert global mass and energy balance closure ($|\dot{m}_{\text{in}} - \dot{m}_{\text{out}}| / \dot{m}_{\text{in}} < 10^{-6}$) before accepting any solution.

## 5. Verification Gate
- `python3 -c 'import math, numpy as np; ...'`
