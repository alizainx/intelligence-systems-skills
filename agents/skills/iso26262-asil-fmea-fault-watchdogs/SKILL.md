---
name: iso26262-asil-fmea-fault-watchdogs
id: ISS-160
token_budget: 800
chain_with: [control-barrier-functions-qp-shield, rtos-rma-edf-schedulability, can-fd-spi-i2c-automotive-bus]
description: "ISO 26262 (ASIL A-D) & IEC 61508 Functional Safety, FMEA/FTA hazard analysis, Simplex runtime assurance, windowed watchdogs, and Minimal Risk Maneuvers."
---
# `iso26262-asil-fmea-fault-watchdogs` (ISS-160)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ISO 26262 (ASIL A-D) & IEC 61508 Functional Safety, FMEA/FTA hazard analysis, Simplex runtime assurance, windowed watchdogs, and Minimal Risk Maneuvers.
- **Chain (`chain_with`)**: `control-barrier-functions-qp-shield` (ISS-159) -> `rtos-rma-edf-schedulability` (ISS-069) -> `can-fd-spi-i2c-automotive-bus` (ISS-070) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Simplex Architecture & Fault-Tolerant Time Interval (FTTI) Law: Pair complex high-performance/AI planners with a simple, formally verified high-assurance safety controller + decision switch so that any detected fault (sensor staleness, NaN/Inf output, kinematic bound violation, execution overrun) triggers a transition to the Safe State within $\tau_{\text{detect}} + \tau_{\text{react}} < \text{FTTI}$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce a Windowed Watchdog Timer (`WWDT`) that faults if kicked either TOO LATE (deadlock/hang) OR TOO EARLY (runaway fast loop), gated on logical program-flow signatures across all critical tasks.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Validate every actuator command immediately before the hardware driver bus write against physical sanity bounds (`!isnan(u) && !isinf(u) && u >= u_min && u <= u_max && |u - u_prev| <= du_max`).
2. Apply Fault Detection, Isolation, and Recovery (`FDIR`) parity checks across redundant sensors (`|imu_1 - imu_2| > threshold`, `2-out-of-3` TMR voting) to isolate single-point sensor failures (`SPFM >= 99%` for ASIL-D).
3. Define tiered degraded modes: `Nominal -> Degraded Speed Limit (Reduced ODD) -> Minimal Risk Maneuver (In-Lane Controlled Stop) -> Immediate Safe Torque Off (E-Stop)`.
4. Protect safety-critical calibration and state structs in RAM with hardware ECC or software CRC-32 guards checked every control cycle.
5. Verify fault-injection recovery times (`< FTTI`) for every high-RPN failure mode in the FMEA table.

## 5. Verification Gate
- `python3 -c 'import math, zlib; ...'`
