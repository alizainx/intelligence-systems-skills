---
name: h-infinity-mrac-robust-control
id: ISS-155
token_budget: 800
chain_with: [computed-torque-sliding-mode-control, pid-cascade-antiwindup-loops, lqr-ilqr-ddp-optimal-control]
description: "Robust & Adaptive Control: $\mathcal{H}_\infty$ mixed-sensitivity loop shaping, $\mu$-synthesis, Model Reference Adaptive Control (MRAC), and $\mathcal{L}_1$ adaptive control."
---
# `h-infinity-mrac-robust-control` (ISS-155)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Robust & Adaptive Control: $\mathcal{H}_\infty$ mixed-sensitivity loop shaping, $\mu$-synthesis, Model Reference Adaptive Control (MRAC), and $\mathcal{L}_1$ adaptive control.
- **Chain (`chain_with`)**: `computed-torque-sliding-mode-control` (ISS-154) -> `pid-cascade-antiwindup-loops` (ISS-151) -> `lqr-ilqr-ddp-optimal-control` (ISS-152) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Small-Gain & Projection-Modified Adaptation Law: Under unstructured multiplicative uncertainty $\Delta(s)$ with $\|\Delta\|_\infty \le 1$, internal stability holds iff $\|W_u(s) T(s)\|_\infty < 1$ (`Small-Gain Theorem`); in adaptive control (MRAC / $\mathcal{L}_1$), wrap parameter update laws $\dot{\hat{\theta}} = \Gamma \text{Proj}(\hat{\theta}, -\phi e^T P B)$ with a smooth convex Projection Operator or $\sigma$-modification ($-\sigma \hat{\theta}$) to prevent parameter burst/drift under unmodeled disturbances.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- In $\mathcal{L}_1$ Adaptive Control, insert a low-pass filter $C(s)$ ($C(0) = 1$) in the control channel ($u(s) = -C(s) \hat{\eta}(s)$) to decouple fast estimation adaptation rates $\Gamma \gg 1$ from the actuator's physical hardware bandwidth.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check Bode’s Waterbed Integral Constraint ($\int_0^\infty \ln |S(j\omega)|\,d\omega = 0$ for relative degree $\ge 2$): never demand simultaneous high sensitivity attenuation and high roll-off at the same frequency band.
2. Verify that the reference model $A_m$ is Hurwitz and solve the Continuous Lyapunov Equation $A_m^T P + P A_m = -Q$ ($Q \succ 0$) to obtain $P \succ 0$.
3. Include dead-zone modification in adaptive laws when measurement noise $|e(t)| < e_0$ is present so parameters do not adapt to white noise.
4. Avoid unstable pole-zero cancellation between the controller $K(s)$ and plant $G(s)$ in the closed right-half plane ($\text{Re}(s) \ge 0$).
5. Verify worst-case gain/phase margins across $\pm 30\%$ parametric inertia and delay perturbations.

## 5. Verification Gate
- `python3 -c 'import numpy as np, scipy.linalg; ...'`
