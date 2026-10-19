---
name: pinhole-fisheye-camera-calibration
id: ISS-134
token_budget: 800
chain_with: [stereo-disparity-optical-flow-vo, visual-inertial-lidar-odometry, se3-so3-lie-algebra-kinematics]
description: "Camera intrinsic/extrinsic calibration (Pinhole, Brown-Conrady radial-tangential, Kannala-Brandt fisheye), PnP, Epipolar geometry, and Bundle Adjustment."
---
# `pinhole-fisheye-camera-calibration` (ISS-134)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Camera intrinsic/extrinsic calibration (Pinhole, Brown-Conrady radial-tangential, Kannala-Brandt fisheye), PnP, Epipolar geometry, and Bundle Adjustment.
- **Chain (`chain_with`)**: `stereo-disparity-optical-flow-vo` (ISS-135) -> `visual-inertial-lidar-odometry` (ISS-145) -> `se3-so3-lie-algebra-kinematics` (ISS-141) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Hartley-Zisserman Epipolar & Reprojection Law: Calibrate intrinsic matrix $K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$, distortion coefficients, and $SE(3)$ extrinsics $(R, t)$ by minimizing robust Huber/Cauchy reprojection error $\sum_{i,j} \rho(\|u_{ij} - \pi(K, d, R_i, t_i, X_j)\|_2^2)$ via Levenberg-Marquardt with $R^T R = I, \det(R) = +1$, achieving RMS residual $< 0.3$ pixels.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce the chirality depth guard ($Z_{\text{cam}} > z_{\min} > 0$) before projecting 3D points $(X/Z, Y/Z)$ so points behind the camera never alias onto the image plane.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Pre-normalize 2D image coordinates (`Hartley isotropic scaling` so centroid is at origin and mean distance is $\sqrt{2}$) before estimating Homography ($H$) or Fundamental ($F$) matrices via DLT, and enforce $\text{rank}(F) = 2$ via SVD (`s[2] = 0`).
2. Wrap PnP (`EPnP`/`SQPnP`) and Essential matrix (`5-point Nister`) solvers inside LO-RANSAC with adaptive iteration count $N = \frac{\log(1 - p)}{\log(1 - w^s)}$ ($p=0.999$).
3. Precompute undistortion rectification lookup maps (`initUndistortRectifyMap`) once at startup so runtime image rectification executes as a fast bilinear GPU/SIMD table lookup.
4. Audit calibration observability: require target board poses across all image corners and tilted roll/pitch angles (planar targets parallel to the sensor cannot disambiguate focal length $f$ from $t_z$).
5. Verify $E = [t]_\times R$ singular value constraint ($\sigma_1 = \sigma_2 > 0, \sigma_3 = 0$) and Sampson epipolar error on held-out views.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
