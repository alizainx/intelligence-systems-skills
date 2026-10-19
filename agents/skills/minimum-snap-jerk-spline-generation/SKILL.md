---
name: minimum-snap-jerk-spline-generation
id: ISS-149
token_budget: 800
chain_with: [frenet-corridor-dynamic-avoidance, uav-se3-geometric-flight-control, scp-ipopt-trajectory-optimization]
description: "Piecewise polynomial trajectory generation (Minimum-Jerk $C^3$ 5th-order & Minimum-Snap $C^4$ 7th-order splines), flat-output differential flatness, and time allocation."
---
# `minimum-snap-jerk-spline-generation` (ISS-149)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Piecewise polynomial trajectory generation (Minimum-Jerk $C^3$ 5th-order & Minimum-Snap $C^4$ 7th-order splines), flat-output differential flatness, and time allocation.
- **Chain (`chain_with`)**: `frenet-corridor-dynamic-avoidance` (ISS-148) -> `uav-se3-geometric-flight-control` (ISS-157) -> `scp-ipopt-trajectory-optimization` (ISS-150) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Mellinger-Kumar Differential-Flatness & Unconstrained-QP Substitution Law: Solve multi-segment minimum-snap ($k=4$, degree $2k-1=7$) or minimum-jerk ($k=3$, degree $5$) splines by mapping coefficient vectors $p = M^{-1} D [d_F^T, d_P^T]^T$ into fixed boundary derivatives $d_F$ and free intermediate waypoint derivatives $d_P^* = -R_{PP}^{-1} R_{FP}^T d_F$, eliminating ill-conditioned Vandermonde inversions $T^7$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Normalize each segment's local time parameter to $\tau = (t - t_m) / T_m \in [0, 1]$ during matrix construction so condition number $\kappa(M)$ stays independent of total trajectory duration.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enforce continuity of derivatives $0..k-1$ (position, velocity, acceleration, jerk) at every interior segment junction.
2. Enforce convex hull safety by representing polynomials in the Bernstein (Bezier) basis ($B_i^n(\tau) = \binom{n}{i} \tau^i (1-\tau)^{n-i} \ge 0, \sum B_i^n = 1$) constrained entirely inside convex Safe Flight Corridor (`SFC`) polyhedra.
3. Iteratively refine segment durations $T_m$ (starting from trapezoidal velocity times) by uniform time-scaling $T_m \leftarrow \alpha T_m$ whenever peak velocity $\|v(t)\|/v_{\max}$ or acceleration $\|a(t)\|/a_{\max}$ exceeds `1.0` (since $\dot{p} \propto \alpha^{-1}, \ddot{p} \propto \alpha^{-2}$).
4. Verify flat-output singularity avoidance for quadrotors: total thrust vector $\|\vec{a}(t) + g \vec{e}_3\|_2 > \epsilon > 0$ (never passing through zero-G freefall where body attitude is undefined).
5. Assert boundary endpoint and junction continuity residuals $< 10^{-8}$ across all generated segments.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
