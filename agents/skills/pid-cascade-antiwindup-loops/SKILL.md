---
name: pid-cascade-antiwindup-loops
id: ISS-151
token_budget: 800
chain_with: [lqr-ilqr-ddp-optimal-control, stm32-dma-timer-peripherals, buck-boost-foc-power-electronics]
description: "Discrete-time PID & Cascade control loops, back-calculation integrator anti-windup, filtered derivative on measurement, and Bode/Nyquist stability margins."
---
# `pid-cascade-antiwindup-loops` (ISS-151)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Discrete-time PID & Cascade control loops, back-calculation integrator anti-windup, filtered derivative on measurement, and Bode/Nyquist stability margins.
- **Chain (`chain_with`)**: `lqr-ilqr-ddp-optimal-control` (ISS-152) -> `stm32-dma-timer-peripherals` (ISS-067) -> `buck-boost-foc-power-electronics` (ISS-176) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Åström Anti-Windup & Filtered-Measurement-Derivative Law: Never differentiate the raw error $e_k = r_k - y_k$ (which causes infinite derivative kick on setpoint steps $r_k$ and amplifies high-frequency sensor noise); compute a low-pass filtered derivative strictly on the negative measurement $D_k = \frac{\tau_d}{\tau_d + N T_s} D_{k-1} - \frac{K_d N}{\tau_d + N T_s}(y_k - y_{k-1})$ ($N \in [8, 20]$) and clamp integrator windup whenever actuator output $u_k = \text{sat}(v_k, u_{\min}, u_{\max})$ saturates.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Update the integral term using back-calculation anti-windup ($I_k = I_{k-1} + \left(K_i e_k + \frac{1}{T_t}(u_k - v_k)\right) T_s$) or conditional integration (freezing $I_k$ when $v_k \neq u_k$ and $\text{sign}(e_k) == \text{sign}(v_k)$).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Scale all integral and derivative gains explicitly by the exact discrete sample period $T_s$ (`dt`), guarding against $T_s \le 0$ or large scheduling stalls ($T_s > 5 T_{\text{nominal}}$).
2. Ensure Bumpless Transfer when switching between manual/idle and closed-loop automatic modes by initializing $I_0 = u_{\text{manual}} - K_p e_0$ and $y_{-1} = y_0$.
3. In Cascade Control (`Position -> Velocity -> Current/Torque`), ensure the inner loop bandwidth $\omega_{c,\text{inner}}$ is at least $5\times$ to $10\times$ faster than the outer loop bandwidth.
4. Verify open-loop stability margins before deployment: Gain Margin $\text{GM} \ge 6\text{ dB}$, Phase Margin $\text{PM} \ge 45^\circ$, and peak sensitivity $\|S(j\omega)\|_\infty < 2.0$.
5. Test step response, disturbance rejection, and actuator saturation recovery in closed-loop simulation.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
