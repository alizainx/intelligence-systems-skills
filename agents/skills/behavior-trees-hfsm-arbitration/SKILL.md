---
name: behavior-trees-hfsm-arbitration
id: ISS-132
token_budget: 800
chain_with: [hierarchical-autonomy-architecture, ltl-mission-planning-contingencies, iso26262-asil-fmea-fault-watchdogs]
description: "Behavior Trees (`SUCCESS`/`FAILURE`/`RUNNING` tick engine), Hierarchical Finite State Machines (HFSM), preemption, blackboard contracts, and recovery watchdogs."
---
# `behavior-trees-hfsm-arbitration` (ISS-132)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Behavior Trees (`SUCCESS`/`FAILURE`/`RUNNING` tick engine), Hierarchical Finite State Machines (HFSM), preemption, blackboard contracts, and recovery watchdogs.
- **Chain (`chain_with`)**: `hierarchical-autonomy-architecture` (ISS-131) -> `ltl-mission-planning-contingencies` (ISS-133) -> `iso26262-asil-fmea-fault-watchdogs` (ISS-160) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Reactive Priority-Preemption Law: Structure Behavior Trees with a top-level reactive `Fallback` (`Selector`) whose leftmost child is always the highest-priority Safety/Emergency branch (`BatteryCritical / CollisionImminent / LocalizationLost -> ExecuteMRM`), ticked on every cycle so hazardous states preempt active nominal `RUNNING` subtasks in `1` tick.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Guarantee that every leaf action node returns (`SUCCESS`, `FAILURE`, or `RUNNING`) within `< 0.5 ms` without blocking the tick thread, delegating long-running motion goals to asynchronous action servers.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Whenever a higher-priority branch preempts a `RUNNING` child subtree, invoke `halt()` recursively on all preempted `RUNNING` nodes so actuators and goal handles are cleanly cancelled.
2. Bound recovery fallback loops (`ClearCostmap -> BackUp -> Replan`) with an explicit retry counter (`max_retries = 3`) and cooldown timer to prevent chattering oscillations.
3. Type-check and schema-validate all Blackboard keys at tree initialization so runtime missing-key exceptions are impossible.
4. Verify HFSM / Behavior Tree liveness and reachability: every non-terminal state must have a deterministic transition path to either `GoalReached` or `SafeStop`.
5. Log state/node transitions with monotonic timestamps for deterministic post-incident replay.

## 5. Verification Gate
- `python3 -c 'import enum; ...'`
