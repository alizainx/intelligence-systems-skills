---
name: ackermann-bicycle-tire-dynamics
id: ISS-156
token_budget: 800
chain_with: [adas-sotif-odd-monitoring, linear-nonlinear-mpc-qp-solvers, frenet-corridor-dynamic-avoidance]
description: "Autonomous ground vehicle dynamics: kinematic & dynamic single-track bicycle models, Pacejka tire slip/cornering stiffness, Stanley/Pure Pursuit, and friction circles."
---
# `ackermann-bicycle-tire-dynamics` (ISS-156)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Autonomous ground vehicle dynamics: kinematic & dynamic single-track bicycle models, Pacejka tire slip/cornering stiffness, Stanley/Pure Pursuit, and friction circles.
- **Chain (`chain_with`)**: `adas-sotif-odd-monitoring` (ISS-140) -> `linear-nonlinear-mpc-qp-solvers` (ISS-153) -> `frenet-corridor-dynamic-avoidance` (ISS-148) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Low-Speed Tire-Slip Singularity & Friction-Circle Law: Because tire slip angles $\alpha_f = \delta - \text{atan2}(v_y + l_f r, v_x)$ and $\alpha_r = -\text{atan2}(v_y - l_r r, v_x)$ divide by longitudinal velocity $v_x$, blend smoothly from the Kinematic Bicycle Model at low speeds ($|v_x| < 1.5\text{ m/s}$) to the Dynamic Tire Bicycle Model at higher speeds ($|v_x| > 3.0\text{ m/s}$), and constrain combined forces inside the Kamm Friction Ellipse $(F_x / (\mu_x F_z))^2 + (F_y / (\mu_y F_z))^2 \le 1$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Scale Pure Pursuit lookahead distance $L_d = \text{clamp}(L_0 + k_v |v_x|, L_{\min}, L_{\max})$ with velocity and compute steering $\delta = \text{atan2}(2 L \sin\alpha, L_d)$, or use the front-axle Stanley law $\delta = \psi_e + \text{atan2}(k e_{fa}, v_{\text{soft}} + |v_x|)$.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Compute the vehicle Understeer Gradient $K_{\text{us}} = \frac{m}{L}\left(\frac{l_r}{C_{\alpha f}} - \frac{l_f}{C_{\alpha r}}\right)$ and ensure $K_{\text{us}} \ge 0$ (or active yaw-rate stabilization when $K_{\text{us}} < 0$ above critical speed $v_{\text{crit}} = \sqrt{-g L / K_{\text{us}}}$).
2. Account for longitudinal load transfer during braking/acceleration ($F_{z,f} = \frac{m g l_r - m a_x h_{\text{cg}}}{L},\; F_{z,r} = \frac{m g l_f + m a_x h_{\text{cg}}}{L}$) when bounding available front/rear lateral cornering grip.
3. Measure cross-track error $e_{fa}$ from the center of the FRONT axle for forward Stanley control (and rear axle when driving in reverse).
4. Enforce physical steering angle $|\delta| \le \delta_{\max}$ AND steering rack rate $|\dot{\delta}| \le \dot{\delta}_{\max}$ in all controllers.
5. Verify lateral cross-track RMSE $< 0.05\text{ m}$ and yaw stability across double-lane-change (ISO 3888-2) maneuvers.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
