---
name: pointcloud-voxel-icp-ndt-registration
id: ISS-136
token_budget: 800
chain_with: [visual-inertial-lidar-odometry, 3d-lidar-radar-camera-bev-fusion, se3-so3-lie-algebra-kinematics]
description: "3D LiDAR point-cloud processing: voxel downsampling, RANSAC ground segmentation, Point-to-Plane ICP, GICP, NDT registration, and deskewing."
---
# `pointcloud-voxel-icp-ndt-registration` (ISS-136)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: 3D LiDAR point-cloud processing: voxel downsampling, RANSAC ground segmentation, Point-to-Plane ICP, GICP, NDT registration, and deskewing.
- **Chain (`chain_with`)**: `visual-inertial-lidar-odometry` (ISS-145) -> `3d-lidar-radar-camera-bev-fusion` (ISS-137) -> `se3-so3-lie-algebra-kinematics` (ISS-141) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Point-to-Plane Lie-Perturbation ICP Law: Minimize point-to-plane residuals $\sum_i \rho\left((n_i^T (R \exp([\delta\xi]_\times) p_i + t + \delta t - q_i))^2\right)$ on $SE(3)$ where Jacobian $J_i = [-(R p_i \times n_i)^T, n_i^T] \in \mathbb{R}^{1 \times 6}$ and solve $(J^T W J + \lambda I)\delta\xi = -J^T W r$ via Cholesky/SVD with observability conditioning checks.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Motion-undistort (deskew) every spinning/solid-state LiDAR sweep by interpolating each point's relative timestamp $t_k \in [t_0, t_1]$ using high-rate IMU/wheel odometry BEFORE voxelization or registration.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Filter raw point clouds first: strip `NaN`/`Inf` coordinates, enforce min/max range ($r_{\min} \le \|p\|_2 \le r_{\max}$ to remove ego-vehicle self-hits), and apply `O(N)` spatial hash-grid voxel downsampling.
2. Check the smallest eigenvalue $\lambda_{\min}(J^T W J)$ along all 6 DOF before applying an ICP update; in geometrically degenerate corridors/tunnels where $\lambda_k < \tau$, project out the unobservable eigenvector direction (`Zhang degeneracy mitigation`) so the pose never slides along featureless walls.
3. Segment ground planes via concentric zone-based RANSAC (`Patchwork++` style) with surface-normal uprightness guards ($n_z > \cos(15^\circ)$).
4. Cluster non-ground obstacles using Euclidean/DBSCAN spatial hashing with adaptive distance thresholds proportional to range $r \Delta\theta$.
5. Verify ICP convergence, fitness score (inlier fraction), and $SE(3)$ validity ($\|R^T R - I\|_F < 10^{-6}$) on every scan.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
