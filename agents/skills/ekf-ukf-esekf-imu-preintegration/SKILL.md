---
name: ekf-ukf-esekf-imu-preintegration
id: ISS-142
token_budget: 800
chain_with: [se3-so3-lie-algebra-kinematics, factor-graph-isam2-pose-slam, visual-inertial-lidar-odometry]
description: "Error-State Extended Kalman Filter (ES-EKF), Unscented Kalman Filter (UKF), Forster on-manifold IMU preintegration, and Joseph-form covariance updates."
---
# `ekf-ukf-esekf-imu-preintegration` (ISS-142)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Error-State Extended Kalman Filter (ES-EKF), Unscented Kalman Filter (UKF), Forster on-manifold IMU preintegration, and Joseph-form covariance updates.
- **Chain (`chain_with`)**: `se3-so3-lie-algebra-kinematics` (ISS-141) -> `factor-graph-isam2-pose-slam` (ISS-143) -> `visual-inertial-lidar-odometry` (ISS-145) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Error-State Manifold & Joseph-Form Law: Estimate nominal state $[R, p, v, b_g, b_a]$ nonlinearly at IMU rate while evolving a minimal tangent-space error state $\delta x = [\delta\theta, \delta p, \delta v, \delta b_g, \delta b_a] \in \mathbb{R}^{15}$ with covariance updated via the Joseph stabilized formula $P^+ = (I - K H) P^- (I - K H)^T + K R K^T$, followed by error injection ($R \leftarrow R \exp([\delta\theta]_\times)$) and tangent-space reset.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Preintegrate high-rate IMU measurements between keyframes $i$ and $j$ on $SO(3) \times \mathbb{R}^6$ ($\Delta R_{ij}, \Delta v_{ij}, \Delta p_{ij}$) with first-order Jacobians w.r.t. biases ($\frac{\partial \Delta}{\partial b_g}, \frac{\partial \Delta}{\partial b_a}$) so bias updates never require re-integrating raw IMU buffers.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Symmetrize covariance matrices explicitly after every step ($P \leftarrow \frac{1}{2}(P + P^T)$) and assert positive definiteness ($\lambda_{\min}(P) > 0$).
2. Gate every external measurement (GNSS, LiDAR, AprilTag, wheel odometry) via the Normalized Innovation Squared (`NIS`: $\nu^T S^{-1} \nu \le \chi^2_{\text{df}, 0.99}$) to reject multipath and outlier glitches.
3. Handle out-of-sequence (delayed) camera/GNSS measurements by maintaining a ring buffer of state snapshots and re-propagating IMU measurements from $t_{\text{meas}}$ to $t_{\text{now}}$.
4. Check Normalized Estimation Error Squared (`NEES`) consistency in simulation against ground truth.
5. Detect stationary zero-velocity intervals (`ZUPT` when IMU accel/gyro variance $< \tau$) to clamp velocity drift and calibrate gyro bias online.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
