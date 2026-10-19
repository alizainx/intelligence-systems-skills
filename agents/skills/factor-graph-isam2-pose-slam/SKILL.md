---
name: factor-graph-isam2-pose-slam
id: ISS-143
token_budget: 800
chain_with: [se3-so3-lie-algebra-kinematics, ekf-ukf-esekf-imu-preintegration, visual-inertial-lidar-odometry]
description: "Factor-graph nonlinear least-squares SLAM (Gauss-Newton, Levenberg-Marquardt, Dogleg, iSAM2 Bayes Tree), Gauge freedom fixing, and robust M-estimators."
---
# `factor-graph-isam2-pose-slam` (ISS-143)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Factor-graph nonlinear least-squares SLAM (Gauss-Newton, Levenberg-Marquardt, Dogleg, iSAM2 Bayes Tree), Gauge freedom fixing, and robust M-estimators.
- **Chain (`chain_with`)**: `se3-so3-lie-algebra-kinematics` (ISS-141) -> `ekf-ukf-esekf-imu-preintegration` (ISS-142) -> `visual-inertial-lidar-odometry` (ISS-145) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Gauge-Fixing & Sparse-Cholesky Law: Anchor the first pose node $x_0$ with a strong prior factor (fixing the 6-DOF global gauge freedom of $SE(3)$ SLAM so the information matrix $\Lambda = J^T \Sigma^{-1} J$ is strictly positive definite), and solve $(J^T \Sigma^{-1} J + \lambda I)\delta x = -J^T \Sigma^{-1} r$ using variable-reordered (`COLAMD`/`AMD`) sparse Cholesky/QR factorization.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Wrap all loop-closure factors in a robust M-estimator kernel (`Huber`, `Cauchy`, `DCS`, or `GNC` Graduated Non-Convexity) so a false-positive loop closure cannot catastrophically twist the map.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Retract tangent-space increments onto the manifold at every solver iteration ($T_i \leftarrow T_i \oplus \delta \xi_i$) and linearize Jacobians consistently in either local body or global tangent conventions.
2. Bound active sliding-window optimization size via Schur-complement Marginalization (`FEJ` First-Estimate Jacobians on marginalized variables so nullspace observability is never artificially corrupted).
3. Verify loop-closure candidates via geometric consistency (RANSAC $SE(3)$ inlier count + pairwise consistency maximization `PCM`) BEFORE inserting them into the factor graph.
4. Monitor Relative Pose Error (`RPE`) and Absolute Trajectory Error (`ATE` Umeyama alignment) before and after optimization.
5. Verify analytical factor Jacobians against numerical finite differences on $SE(3)$ (`max_err < 1e-6`).

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
