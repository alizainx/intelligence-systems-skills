---
name: semantic-occupancy-grid-mapping
id: ISS-139
token_budget: 800
chain_with: [pointcloud-voxel-icp-ndt-registration, astar-hybrid-astar-lattice-search, frenet-corridor-dynamic-avoidance]
description: "2D/3D probabilistic log-odds occupancy grids (OctoMap/Voxblox), TSDF/ESDF signed distance fields, dynamic clearing, and C-space inflation."
---
# `semantic-occupancy-grid-mapping` (ISS-139)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: 2D/3D probabilistic log-odds occupancy grids (OctoMap/Voxblox), TSDF/ESDF signed distance fields, dynamic clearing, and C-space inflation.
- **Chain (`chain_with`)**: `pointcloud-voxel-icp-ndt-registration` (ISS-136) -> `astar-hybrid-astar-lattice-search` (ISS-146) -> `frenet-corridor-dynamic-avoidance` (ISS-148) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Moravec Log-Odds Clamping Law: Update cell occupancy recursively in log-odds space $L(m_i | z_{1:t}) = \text{clamp}\left(L(m_i | z_{1:t-1}) + \ell_{\text{meas}}(m_i, z_t), L_{\min}, L_{\max}\right)$ where $\ell = \log\frac{p}{1-p}$ and clamping saturation bounds $[L_{\min}, L_{\max}]$ (e.g., $[-4.0, +4.0]$) guarantee that dynamically vacated obstacles can be cleared in a bounded number of free-space raycasts.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Traverse sensor rays in 2D/3D using Amanatides-Woo / Bresenham integer voxel traversal (`O(ray_length / res)`) and compute Euclidean Signed Distance Fields (`ESDF`) incrementally for collision checking.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Inflate occupied cells by at least the robot's inscribed radius $r_{\text{inscribed}}$ (rigid lethal zone) and circumscribed radius $r_{\text{circum}}$ (exponential decay cost) so point-mass lookups remain collision-safe.
2. Distinguish `Unknown` ($L = 0, p = 0.5$) from `Free` ($L < L_{\text{free}}$) and `Occupied` ($L > L_{\text{occ}}$): never treat unobserved shadow regions behind obstacles as traversable free space in safety-critical speeds.
3. Use a rolling-window circular buffer (`ringbuffer grid`) centered on the ego vehicle for local high-resolution costmaps to avoid memory allocation or full-array copying as the robot moves.
4. Protect safety-critical non-visible obstacles (low curbs, stairs, glass walls detected by short-range ultrasonic/bumper/ToF) in a separate persistent layer that long-range 2D planar LiDAR rays cannot clear.
5. Verify raycast consistency and ESDF gradient accuracy ($\|\nabla d(x)\|_2 \approx 1$) against analytical shapes.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
