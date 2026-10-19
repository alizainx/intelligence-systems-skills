---
name: pcb-impedance-crosstalk-emc-layout
id: ISS-178
token_budget: 800
chain_with: [modified-nodal-analysis-spice-circuits, buck-boost-foc-power-electronics, can-fd-spi-i2c-automotive-bus]
description: "High-speed PCB & hardware engineering: controlled microstrip/stripline impedance ($Z_0$), return-path continuity, decoupling capacitor PDN, crosstalk, and IPC-2152 thermal."
---
# `pcb-impedance-crosstalk-emc-layout` (ISS-178)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: High-speed PCB & hardware engineering: controlled microstrip/stripline impedance ($Z_0$), return-path continuity, decoupling capacitor PDN, crosstalk, and IPC-2152 thermal.
- **Chain (`chain_with`)**: `modified-nodal-analysis-spice-circuits` (ISS-175) -> `buck-boost-foc-power-electronics` (ISS-176) -> `can-fd-spi-i2c-automotive-bus` (ISS-070) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- High-Frequency Return-Current Law: Above a few kilohertz, return current does NOT follow the path of least resistance (`DC`); it follows the path of least loop inductance ($Z = R + j\omega L$) directly beneath the signal trace in the adjacent continuous reference plane; therefore, NEVER route a high-speed edge ($t_r < 2\text{ ns}$, USB/PCIe/DDR/SPI-CLK/RGMII) across a split reference plane or void.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Whenever a high-speed signal changes layers via a signal via, place a Ground Return Stitching Via within `< 1.5 mm` (`60 mil`) when referencing two `GND` planes (or a stitching capacitor when transitioning between `GND` and `PWR` planes).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Treat any interconnect as a transmission line requiring source/load impedance matching ($Z_0 = \sqrt{L'/C'} \approx 50\,\Omega$ single-ended, $90/100\,\Omega$ differential) whenever propagation delay $t_{pd} = \ell \sqrt{\varepsilon_{\text{eff}}} / c_0 > t_{\text{rise}} / 6$.
2. Keep Power Distribution Network (`PDN`) target impedance $Z_{\text{PDN}}(f) \le \frac{\Delta V_{\text{ripple, max}}}{I_{\text{transient, max}}}$ from DC to $f_{\text{knee}} = 0.5 / t_{\text{rise}}$ using low-inductance `0402`/`0201` MLCC capacitors with via pairs directly at the pad (minimizing mounting loop inductance $L_{\text{ESL}}$).
3. Minimize inductive/capacitive crosstalk by enforcing the `3W` (or `5W` for clocks/RF) center-to-center trace spacing rule and keeping tightly coupled differential pairs length-matched within `< 0.125 mm` (`5 mil`) intra-pair skew.
4. Size power traces and copper pours using IPC-2152 current-capacity equations for a conservative $\Delta T \le 10-20^\circ\text{C}$ temperature rise.
5. Place TVS ESD protection diodes right at the external connector pins BEFORE the signal reaches internal IC traces.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
