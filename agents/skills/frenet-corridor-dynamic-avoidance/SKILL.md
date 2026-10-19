---
name: frenet-corridor-dynamic-avoidance
id: ISS-148
token_budget: 800
chain_with: [astar-hybrid-astar-lattice-search, minimum-snap-jerk-spline-generation, imm-jpda-multi-object-tracking]
description: "Frenet-frame $(s, d)$ spatio-temporal trajectory planning, Velocity Obstacles / ORCA, Safe Flight Corridors (SFC), and contingency braking profiles."
---
# `frenet-corridor-dynamic-avoidance` (ISS-148)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Frenet-frame $(s, d)$ spatio-temporal trajectory planning, Velocity Obstacles / ORCA, Safe Flight Corridors (SFC), and contingency braking profiles.
- **Chain (`chain_with`)**: `astar-hybrid-astar-lattice-search` (ISS-146) -> `minimum-snap-jerk-spline-generation` (ISS-149) -> `imm-jpda-multi-object-tracking` (ISS-138) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Werling Frenet-Decoupling & Singularity Law: Project Cartesian state $(x, y, v, \theta, \kappa)$ onto a twice-differentiable ($C^2$ cubic spline) reference path $(s, d)$ ONLY within the non-singular tubular neighborhood $1 - \kappa(s) d > \epsilon > 0$ (where $d$ never exceeds the center of curvature $1/\kappa(s)$), decoupling longitudinal $s(t)$ (quartic/quintic) and lateral $d(t)$ (quintic) profiles before checking exact coupled Cartesian kinematic constraints.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Inflate dynamic obstacle bounding polygons over prediction horizon $t \in [0, T]$ by the covariance uncertainty ellipse $3\sqrt{\lambda_i(\Sigma_t)}$ to form spatiotemporal safe corridors.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Evaluate every candidate Frenet trajectory in Cartesian space before selection: verify global curvature $|\kappa(t)| \le \kappa_{\max}$, total friction-circle acceleration $\sqrt{a_{\text{lon}}^2 + a_{\text{lat}}^2} \le \mu g$, and zero footprint overlap across all $t_k$.
2. Stitch the new planning cycle from the previously committed trajectory at $t_{\text{now}} + \Delta t_{\text{plan}}$ (continuity stitching) so initial position, velocity, acceleration, and jerk match actuator state with zero step discontinuity.
3. In multi-agent pedestrian/robot environments, enforce Reciprocal Velocity Obstacles (`ORCA` half-plane linear constraints in velocity space) to eliminate reciprocal dance oscillations.
4. Always include an emergency longitudinal stopping profile inside the current lane (`d_target = d_current, v_end = 0`) in the candidate set as a guaranteed feasible fallback.
5. Verify zero collisions against moving obstacles across randomized intersection and overtaking scenarios.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
