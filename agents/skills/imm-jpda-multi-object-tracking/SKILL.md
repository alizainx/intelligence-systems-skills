---
name: imm-jpda-multi-object-tracking
id: ISS-138
token_budget: 800
chain_with: [3d-lidar-radar-camera-bev-fusion, ekf-ukf-esekf-imu-preintegration, frenet-corridor-dynamic-avoidance]
description: "Multi-Object Tracking (MOT): Interacting Multiple Model (IMM) filters (CV/CA/CTRV), Mahalanobis gating, Hungarian/Murty data association, and track lifecycle."
---
# `imm-jpda-multi-object-tracking` (ISS-138)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Multi-Object Tracking (MOT): Interacting Multiple Model (IMM) filters (CV/CA/CTRV), Mahalanobis gating, Hungarian/Murty data association, and track lifecycle.
- **Chain (`chain_with`)**: `3d-lidar-radar-camera-bev-fusion` (ISS-137) -> `ekf-ukf-esekf-imu-preintegration` (ISS-142) -> `frenet-corridor-dynamic-avoidance` (ISS-148) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Mahalanobis Gating & Bipartite Assignment Law: Compute the innovation $\nu_{ij} = z_j - H \hat{x}_i$ and innovation covariance $S_{ij} = H P_i H^T + R_j$ for track $i$ and detection $j$, reject pairs violating the $\chi^2_{\text{df}, 0.99}$ Mahalanobis gate ($d_{M}^2 = \nu_{ij}^T S_{ij}^{-1} \nu_{ij} > \gamma$) OR 3D GIoU gate, and solve global one-to-one assignment via the Jonker-Volgenant / Hungarian algorithm in $O(N^3)$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Fuse Constant-Velocity (`CV`), Constant-Acceleration (`CA`), and Constant-Turn-Rate-and-Velocity (`CTRV`) motion hypotheses via an Interacting Multiple Model (`IMM`) filter so both straight-line cruising and sharp intersection turns are tracked with zero lag.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Manage track lifecycles with a deterministic `M-of-N` confirmation state machine (`Tentative -> Confirmed` after $M=3$ hits in $N=4$ frames; `Confirmed -> Coasted -> Deleted` after $K_{\max}$ missed frames adjusted for occlusion geometry).
2. In occluded zones (where a track lies behind a closer detected obstacle along the sensor ray), freeze track deletion counters and inflate velocity covariance linearly with coasting time.
3. Normalize heading angles inside innovation vectors via `atan2(sin(z_yaw - x_yaw), cos(z_yaw - x_yaw))` so $\pm \pi$ wrap-around never causes false track splits.
4. Update state covariances using the Joseph stabilized form $P^+ = (I - K H) P^- (I - K H)^T + K R K^T$ to guarantee symmetry and positive-definiteness.
5. Evaluate tracking quality via `HOTA`, `MOTA`, `MOTP`, and ID-Switch (`IDSW`) rates.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
