---
name: se3-so3-lie-algebra-kinematics
id: ISS-141
token_budget: 800
chain_with: [ekf-ukf-esekf-imu-preintegration, factor-graph-isam2-pose-slam, computed-torque-sliding-mode-control]
description: "3D rigid-body kinematics on $SO(3)$ and $SE(3)$ Lie groups, Rodriguez exponential/logarithmic maps, Adjoint transformations, and Damped Least-Squares IK."
---
# `se3-so3-lie-algebra-kinematics` (ISS-141)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: 3D rigid-body kinematics on $SO(3)$ and $SE(3)$ Lie groups, Rodriguez exponential/logarithmic maps, Adjoint transformations, and Damped Least-Squares IK.
- **Chain (`chain_with`)**: `ekf-ukf-esekf-imu-preintegration` (ISS-142) -> `factor-graph-isam2-pose-slam` (ISS-143) -> `computed-torque-sliding-mode-control` (ISS-154) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lie-Group Manifold Closure Law: Never represent 3D orientations using Euler angles (which suffer Gimbal Lock at $\theta = \pm \pi/2$) or add/subtract rotation matrices directly; evolve rotations strictly on $SO(3)$ via the Rodrigues exponential map $\exp([\phi]_\times) = I + \frac{\sin\theta}{\theta}[\phi]_\times + \frac{1 - \cos\theta}{\theta^2}[\phi]_\times^2$ (using Taylor series $1 - \theta^2/6$ and $1/2 - \theta^2/24$ for $\theta = \|\phi\|_2 < 10^{-7}$).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Solve manipulator Inverse Kinematics via Levenberg-Marquardt / Damped Least Squares ($\Delta q = J^T (J J^T + \lambda^2 I)^{-1} e$ where $\lambda$ scales up near kinematic singularities $\sigma_{\min}(J) < \tau$) and enforce joint position/velocity limits.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Re-project rotation matrices onto $SO(3)$ via SVD polar decomposition ($U \Sigma V^T \to U \text{diag}(1, 1, \det(U V^T)) V^T$) or normalize unit quaternions ($q \leftarrow q / \|q\|_2$ with hemisphere continuity $q \cdot q_{\text{prev}} \ge 0$) after long integration chains.
2. Transform twists $\mathcal{V}_b = (\omega_b, v_b) \in \mathbb{R}^6$ and wrenches $\mathcal{F}_b = (\tau_b, f_b)$ across frames using the $6 \times 6$ Adjoint matrix $\text{Ad}_{T_{ab}}$ ($\mathcal{V}_a = \text{Ad}_{T_{ab}} \mathcal{V}_b, \; \mathcal{F}_a = \text{Ad}_{T_{ba}}^T \mathcal{F}_b$).
3. Verify the Product-of-Exponentials (PoE) forward kinematics $T(q) = e^{[\mathcal{S}_1] q_1} \cdots e^{[\mathcal{S}_n] q_n} M$ against analytical link-frame geometry at $q = 0$.
4. Verify geometric Jacobian columns $J_i(q)$ against central finite differences on the $SE(3)$ manifold (`atol < 1e-6`).
5. Explicitly document quaternion ordering (`Hamilton [w, x, y, z]` vs `JPL/ROS [x, y, z, w]`) at every module interface.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
