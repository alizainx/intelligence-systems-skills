---
name: modified-nodal-analysis-spice-circuits
id: ISS-175
token_budget: 800
chain_with: [buck-boost-foc-power-electronics, pcb-impedance-crosstalk-emc-layout, svd-qr-cholesky-conditioned-linalg]
description: "Analog & digital circuit analysis: Modified Nodal Analysis (MNA $G x = i$), Newton-Raphson nonlinear diode/MOSFET DC operating point, AC Bode response, and transient BDF."
---
# `modified-nodal-analysis-spice-circuits` (ISS-175)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Analog & digital circuit analysis: Modified Nodal Analysis (MNA $G x = i$), Newton-Raphson nonlinear diode/MOSFET DC operating point, AC Bode response, and transient BDF.
- **Chain (`chain_with`)**: `buck-boost-foc-power-electronics` (ISS-176) -> `pcb-impedance-crosstalk-emc-layout` (ISS-178) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Kirchhoff Conservation & MNA Stamp Law: Stamp passive conductances ($G_{ij}$), reactive companions ($C / \Delta t$, $\Delta t / L$), and independent/dependent voltage sources (`B, C, D` incidence blocks augmenting node voltages $v$ with branch currents $i_V$) into the global Modified Nodal Analysis system $\begin{bmatrix} G & B \\ C & D \end{bmatrix} \begin{bmatrix} v \\ i_V \end{bmatrix} = \begin{bmatrix} i_s \\ e_s \end{bmatrix}$, and verify that KCL ($\sum I_{\text{node}} = 0$) and Tellegen's Power Conservation ($\sum V_k I_k = 0$) hold to `< 1e-9` at every node.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Damp nonlinear semiconductor Newton-Raphson steps (limiting PN-junction voltage step $|\Delta V_d| \le 2 V_T \approx 52\text{ mV}$ per iteration via `pnjlim` and adding `Gmin = 1e-12 S` shunt conductance to ground) so exponential $I_s(e^{V_d / (n V_T)} - 1)$ terms never overflow `FP64`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use Trapezoidal or 2nd-order Gear (`BDF2`) companion models for transient capacitor/inductor integration — never Forward Euler (which adds negative numerical damping and causes LC tanks to explode).
2. Avoid Trapezoidal ringing on stiff switching transients by taking a `BDF1`/`BDF2` step immediately after any discontinuous switch/clock edge.
3. Audit Op-Amp circuits for negative feedback stability (Phase Margin $\ge 45^\circ$ at loop gain $|A_{OL}(j\omega) \beta(j\omega)| = 1$), input common-mode range, and slew-rate limiting ($|\dot{V}_{\text{out}}| \le \text{SR}$).
4. Verify CMOS digital path timing: $t_{\text{clk-to-q}} + t_{\text{comb, max}} + t_{\text{setup}} \le T_{\text{clk}} + t_{\text{skew}}$ (Setup) and $t_{\text{clk-to-q, min}} + t_{\text{comb, min}} \ge t_{\text{hold}} + t_{\text{skew}}$ (Hold).
5. Check component thermal/power derating ($P_{\text{actual}} \le 0.5 \cdot P_{\text{rated}}$) across operating temperatures.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
