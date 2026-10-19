---
name: uav-se3-geometric-flight-control
id: ISS-157
token_budget: 800
chain_with: [se3-so3-lie-algebra-kinematics, minimum-snap-jerk-spline-generation, ekf-ukf-esekf-imu-preintegration]
description: "UAV / Multirotor flight dynamics, Lee geometric tracking control on $SE(3)$ (zero gimbal lock), control allocation mixer pseudo-inverse, and motor saturation."
---
# `uav-se3-geometric-flight-control` (ISS-157)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: UAV / Multirotor flight dynamics, Lee geometric tracking control on $SE(3)$ (zero gimbal lock), control allocation mixer pseudo-inverse, and motor saturation.
- **Chain (`chain_with`)**: `se3-so3-lie-algebra-kinematics` (ISS-141) -> `minimum-snap-jerk-spline-generation` (ISS-149) -> `ekf-ukf-esekf-imu-preintegration` (ISS-142) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Lee $SE(3)$ Geometric Attitude-Error Law: Track desired position $x_d(t) \in \mathbb{R}^3$ and heading $\vec{b}_{1d}(t)$ directly on $SE(3)$ without Euler angles by constructing desired body frame $R_d = [\vec{b}_{1c}, \vec{b}_{2d}, \vec{b}_{3d}] \in SO(3)$ (where $\vec{b}_{3d} = \frac{\vec{F}_{\text{des}}}{\|\vec{F}_{\text{des}}\|_2}$) and attitude error $e_R = \frac{1}{2}(R_d^T R - R^T R_d)^\vee$, guaranteeing almost-global exponential stability across inverted/aggressive maneuvers.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In control allocation ($u = B f$, mapping $N$ rotor thrusts $f_i \in [f_{\min}, f_{\max}]$ to total thrust $T$ and moments $M_x, M_y, M_z$), prioritize roll/pitch torque authority over collective thrust and yaw torque when motors saturate.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Guard desired thrust direction computation against zero denominator ($\|\vec{F}_{\text{des}}\|_2 < 10^{-3}$) and cross-product collinearity ($\|\vec{b}_{3d} \times \vec{b}_{1d}\|_2 < 10^{-3}$) by falling back to a safe orthogonal heading vector.
2. Account for aerodynamic rotor drag ($F_{\text{drag}} = -R D R^T v$) and first-order ESC/motor spin-up time constant ($\tau_m \approx 20\text{ ms}$) via feedforward thrust rate compensation.
3. Detect single-rotor failure or actuator saturation via IMU angular-acceleration innovation residuals and switch to reduced-attitude (yaw-free $\vec{b}_3$ primary axis) recovery control.
4. Implement deterministic geofencing, battery voltage sag compensation, and loss-of-RC/ekf failsafe (`Land` / `RTL` / `Disarm`).
5. Verify tracking of figure-8 minimum-snap trajectories and recovery from $150^\circ$ initial attitude errors in 6-DOF nonlinear simulation.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
