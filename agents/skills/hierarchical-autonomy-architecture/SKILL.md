---
name: hierarchical-autonomy-architecture
id: ISS-131
token_budget: 800
chain_with: [behavior-trees-hfsm-arbitration, ros2-dds-qos-realtime-executors, iso26262-asil-fmea-fault-watchdogs]
description: "Sense-Plan-Act hybrid autonomy architecture (`Mission -> Behavior -> Local Planner -> Reactive Controller -> Safety Monitor`), timing budgets, and REP-105 frames."
---
# `hierarchical-autonomy-architecture` (ISS-131)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Sense-Plan-Act hybrid autonomy architecture (`Mission -> Behavior -> Local Planner -> Reactive Controller -> Safety Monitor`), timing budgets, and REP-105 frames.
- **Chain (`chain_with`)**: `behavior-trees-hfsm-arbitration` (ISS-132) -> `ros2-dds-qos-realtime-executors` (ISS-158) -> `iso26262-asil-fmea-fault-watchdogs` (ISS-160) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Multi-Rate Time-Scale Separation Law: Decouple autonomy tiers by strict rate and deterministic WCET bounds: Hardware Safety Interlock (`>= 1000 Hz`), Reactive Torque/Attitude Control (`200-500 Hz`), Local Trajectory Tracking & Collision Shield (`50-100 Hz`), Local Motion Planner (`10-20 Hz`), Behavior Arbitrator (`10 Hz`), and Mission Planner (`1 Hz`) — lower tiers NEVER block waiting for higher tiers.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce ROS 2 REP-103 (SI units: `m, s, rad, kg`, FLU `x-forward, y-left, z-up`) and REP-105 coordinate frame hierarchy (`earth -> map -> odom -> base_link -> sensor_frame`) as a strict single-parent tree.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Every inter-module message must carry a hardware-synchronized `header.stamp` (`CLOCK_MONOTONIC`), `frame_id`, and sequence/validity status; reject messages exceeding staleness threshold $\Delta t_{\max}$.
2. Ensure `odom -> base_link` is continuous and smooth (never discrete jumps) for fast control loops, while global SLAM loop-closure corrections update `map -> odom`.
3. Provide an independent simplex safety monitor capable of overriding nominal planner commands with a Minimal Risk Maneuver (`MRM`) if any heartbeat or invariant fails.
4. Bound end-to-end sensor-to-actuator latency ($\tau_{\text{total}} = \tau_{\text{sense}} + \tau_{\text{plan}} + \tau_{\text{ctrl}} + \tau_{\text{act}}$) and compensate state predictions forward to $t_{\text{act}}$.
5. Verify architecture DAG acyclicity, frame-tree single-parent validity, and timing budget feasibility before deployment.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
