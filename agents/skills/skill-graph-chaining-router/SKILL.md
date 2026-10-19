---
name: skill-graph-chaining-router
id: ISS-195
token_budget: 800
chain_with: [shannon-minimum-token-synthesis, ten-point-zero-defect-precommit-gate, honest-evidence-verification-gate]
description: "O(1) Skill-to-Skill Chaining & DAG Router (`ISS-001`..`ISS-200`): automatic multi-skill composition (`Upstream -> Active -> Downstream`), web/coding fastpaths, and budget enforcement."
---
# `skill-graph-chaining-router` (ISS-195)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: O(1) Skill-to-Skill Chaining & DAG Router (`ISS-001`..`ISS-200`): automatic multi-skill composition (`Upstream -> Active -> Downstream`), web/coding fastpaths, and budget enforcement.
- **Chain (`chain_with`)**: `shannon-minimum-token-synthesis` (ISS-194) -> `ten-point-zero-defect-precommit-gate` (ISS-196) -> `honest-evidence-verification-gate` (ISS-200) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- O(1) Adjacency-Graph Skill-Chaining Law: Every skill in `agents/skills/` embeds an explicit `chain_with` adjacency list of its exact companion skills (`Upstream Prerequisite -> Active Skill -> Downstream Verifier`) so any Coding Agent, OS Agent, or Web Agent resolves multi-domain tasks by following direct `chain_with` pointers in `O(1)` hops without scanning all 200 skills.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce a strict Context Budget Cap: load at most `3` chained skills simultaneously (`~600` tokens total), executing their combined `Zero-Bug Invariants` and `First-Pass Verification Gates` as a unified checklist.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Route **Systems/Kernel tasks** via: `linus-good-taste-pointer-ownership` -> (`c-systems-kernel` | `rust-ownership-nostd` | `zig-comptime-allocators`) -> (`virtual-memory-cow-slab` | `smp-scheduler-cfs-eevdf`) -> `spatial-temporal-memory-mitigations`.
2. Route **Web-Agent / Browser tasks** via: `web-agent-token-budget-compression` -> `accessibility-tree-dom-distillation` -> `deterministic-css-xpath-locators` -> (`spa-hydration-network-idle-sync` | `form-validation-transactional-safety`).
3. Route **Compiler / Reversing tasks** via: `lexer-pratt-lr-glr-parsers` -> `ssa-construction-dominance-frontier` -> (`dataflow-alias-loop-optimizations` | `ssa-lifting-type-reconstruction`) -> `z3-angr-symbolic-concolic-execution`.
4. Route **AI / LLM / Autonomy tasks** via: `zero-leakage-feature-pipelines` -> (`transformer-flash-attention-math` | `paged-attention-kv-cache-engine` | `ekf-ukf-esekf-imu-preintegration`) -> (`linear-nonlinear-mpc-qp-solvers` | `control-barrier-functions-qp-shield`).
5. Always terminate every skill chain with `ten-point-zero-defect-precommit-gate` + `honest-evidence-verification-gate`.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
