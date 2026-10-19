---
name: stereo-disparity-optical-flow-vo
id: ISS-135
token_budget: 800
chain_with: [pinhole-fisheye-camera-calibration, visual-inertial-lidar-odometry, pointcloud-voxel-icp-ndt-registration]
description: "Stereo epipolar rectification, Semi-Global Matching (SGM) disparity & depth uncertainty ($\sigma_Z \propto Z^2$), Lucas-Kanade optical flow, and Visual Odometry."
---
# `stereo-disparity-optical-flow-vo` (ISS-135)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Stereo epipolar rectification, Semi-Global Matching (SGM) disparity & depth uncertainty ($\sigma_Z \propto Z^2$), Lucas-Kanade optical flow, and Visual Odometry.
- **Chain (`chain_with`)**: `pinhole-fisheye-camera-calibration` (ISS-134) -> `visual-inertial-lidar-odometry` (ISS-145) -> `pointcloud-voxel-icp-ndt-registration` (ISS-136) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Quadratic Stereo Depth-Uncertainty Law: From rectified disparity $d = u_L - u_R > 0$ with focal length $f$ and baseline $B$, depth is $Z = \frac{f B}{d}$ and its error covariance grows quadratically with range ($\sigma_Z = \frac{Z^2}{f B} \sigma_d$); therefore, weight 3D point observations by inverse variance $w_i = \sigma_Z^{-2} \propto d^4$ in downstream fusion and VO.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Reject occluded and ambiguous stereo matches using a Left-Right Consistency Check ($|d_L(u, v) - d_R(u - d_L(u, v), v)| \le 1$ pixel), uniqueness ratio (`cost_1 <= 0.9 * cost_2`), and speckle filtering.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Track pyramidal Lucas-Kanade optical flow with forward-backward consistency check ($\|\vec{p}_0 - \vec{p}_{0}^{\text{fb}}\|_2 < 0.5$ px) and minimum structure-tensor eigenvalue guard ($\lambda_{\min}(\sum \nabla I \nabla I^T) > \tau$) to reject aperture-problem edges.
2. Bucketing/grid-filter features (`uniform 32x32 px grid cells`) so visual odometry pose estimation is never dominated by a single textured cluster or moving object.
3. Check motion parallax (median disparity/ray angle $\ge 1.0^\circ$) before triangulating new 3D landmarks to avoid ill-conditioned depth inversion.
4. Fuse wheel/IMU motion priors to seed optical flow windows and detect pure rotation (`homography` fallback vs `essential` matrix).
5. Verify stereo depth accuracy and VO drift (`% translational RMSE per 100m`) on synthetic and KITTI/EuRoC sequences.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
