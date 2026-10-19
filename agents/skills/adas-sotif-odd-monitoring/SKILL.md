---
name: adas-sotif-odd-monitoring
id: ISS-140
token_budget: 800
chain_with: [ackermann-bicycle-tire-dynamics, control-barrier-functions-qp-shield, iso26262-asil-fmea-fault-watchdogs]
description: "ADAS systems (ACC, LKA, AEB), Time-to-Collision (TTC) & Responsibility-Sensitive Safety (RSS) longitudinal/lateral distances, and ISO 21448 SOTIF ODD monitors."
---
# `adas-sotif-odd-monitoring` (ISS-140)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ADAS systems (ACC, LKA, AEB), Time-to-Collision (TTC) & Responsibility-Sensitive Safety (RSS) longitudinal/lateral distances, and ISO 21448 SOTIF ODD monitors.
- **Chain (`chain_with`)**: `ackermann-bicycle-tire-dynamics` (ISS-156) -> `control-barrier-functions-qp-shield` (ISS-159) -> `iso26262-asil-fmea-fault-watchdogs` (ISS-160) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Shalev-Shwartz RSS Safe-Distance Law: Maintain longitudinal following distance $d_{\min} = \max\left(0,\; v_r \rho + \frac{1}{2} a_{\max,\text{accel}} \rho^2 + \frac{(v_r + \rho a_{\max,\text{accel}})^2}{2 a_{\min,\text{brake}}} - \frac{v_f^2}{2 a_{\max,\text{brake}}}\right)$ where $\rho$ is system reaction time, $v_r$ is ego speed, and $v_f$ is lead-vehicle speed; when $d < d_{\min}$ or $\text{TTC} = \frac{d}{v_r - v_f}$ breaches the braking horizon, trigger staged FCW / AEB immediately.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Monitor Operational Design Domain (`ODD`) boundaries continuously (lane-marking confidence, curvature $\kappa \le \kappa_{\max}$, weather visibility, sensor blockage, GPS/HD-map HDOP) and execute a smooth Minimal Risk Maneuver (`MRM`) whenever exiting the ODD.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Prevent AEB false-positive phantom braking (ISO 21448 SOTIF triggering conditions) by requiring multi-frame track persistence AND multi-modal confirmation (Radar + Camera/LiDAR) before commanding full deceleration ($> 4\text{ m/s}^2$).
2. Account for lateral cut-in trajectories and road curvature by computing longitudinal/lateral distances in the lane's Frenet coordinates $(s, d)$ rather than raw Cartesian $+x$.
3. Bound LKA steering torque rate ($|\dot{\tau}_{\text{steer}}| \le \dot{\tau}_{\max}$) and allow immediate driver torque override with zero latch delay.
4. Enforce smooth jerk-limited ACC acceleration profiles ($|j| \le 2.0\text{ m/s}^3$, $a \in [-3.5, +2.0]\text{ m/s}^2$ in comfort mode).
5. Verify zero collisions and zero RSS violations across EuroNCAP CCRs/CCRm/CCRb and cut-in scenarios.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
