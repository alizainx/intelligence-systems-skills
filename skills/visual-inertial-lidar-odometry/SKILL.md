---
name: visual-inertial-lidar-odometry
id: ISS-145
token_budget: 700
chain_with: [ekf-ukf-esekf-imu-preintegration, pointcloud-voxel-icp-ndt-registration, factor-graph-isam2-pose-slam]
description: "Tightly-coupled Visual-Inertial & LiDAR-Inertial Odometry (VIO/LIO), camera-IMU-LiDAR time-offset calibration, and observability-aware initialization."
---
# `visual-inertial-lidar-odometry` (ISS-145)

## 1. First-Principles Invariant
- Gravity-Aligned Observability Law: In Visual-Inertial / LiDAR-Inertial Odometry, global position $(x, y, z)$ and yaw $\psi$ around the gravity vector $\vec{g}$ are unobservable (4-DOF gauge nullspace), whereas roll, pitch, metric scale, velocity, and IMU biases are observable under sufficient excitation; never allow linearization errors to inject fake information into the 4-DOF unobservable subspace (`FEJ` / observability projection).

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Initialize VIO/LIO deterministically by aligning gyroscope rotations with visual/LiDAR frame rotations (`gyro bias`), solving gravity direction and metric scale via linear least squares, and refining gravity on the $S^2$ sphere ($\|\vec{g}\|_2 = 9.80665\text{ m/s}^2$).

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Estimate hardware camera-to-IMU time offset $t_d$ online by augmenting the state vector and applying feature-velocity first-order compensation $u(t + t_d) \approx u(t) + \dot{u} t_d$.
2. Use an incremental spatial k-d tree (`ikd-Tree`) or voxel hash map for sub-millisecond LiDAR-Inertial point-to-plane map updates (`FAST-LIO2` direct feature-less registration).
3. Detect zero-excitation degenerate motions (constant-velocity straight-line motion or pure rotation for monocular VIO) and lock scale/extrinsic updates until multi-axis acceleration returns.
4. Select keyframes by combined parallax, tracked feature ratio, and IMU integration duration (`<= 0.5s`) rather than fixed frame stride.
5. Verify bounded position drift (`< 0.3%` of distance traveled) and continuous 200+ Hz IMU-rate pose output.

## 4. Verification Gate
- `python3 -c 'import numpy as np; ...'`
