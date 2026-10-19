---
name: shannon-minimum-token-synthesis
id: ISS-194
token_budget: 800
chain_with: [skill-graph-chaining-router, web-agent-token-budget-compression, ten-point-zero-defect-precommit-gate]
description: "Claude Shannon Information-Theoretic Token Compression: maximum semantic entropy per token, batched tool execution, zero-filler synthesis, and first-pass accuracy."
---
# `shannon-minimum-token-synthesis` (ISS-194)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Claude Shannon Information-Theoretic Token Compression: maximum semantic entropy per token, batched tool execution, zero-filler synthesis, and first-pass accuracy.
- **Chain (`chain_with`)**: `skill-graph-chaining-router` (ISS-195) -> `web-agent-token-budget-compression` (ISS-129) -> `ten-point-zero-defect-precommit-gate` (ISS-196) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Shannon Rate-Distortion Token Law: Minimize total tokens $R$ (context reads + reasoning + tool calls + output) subject to zero semantic distortion ($D = 0$ on correctness, safety, and user requirements) by maximizing information density $H(X)$ per token and eliminating redundant multi-turn probing.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Execute in a strict 3-Turn Maximum Trajectory whenever possible: **Turn 1 (Parallel Discovery & Skill Load)** -> **Turn 2 (Complete Implementation + Automated Verification in one batched execution)** -> **Turn 3 (Concise Grounded Delivery)**.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never read an entire 5,000-line file into context when a targeted symbol search (`grep -n`) + ranged line view (`StartLine..EndLine`) extracts the exact target function in `< 150` tokens.
2. Write generation and verification logic to a clean script file and execute it once rather than emitting repetitive single-line shell calls across 10 turns.
3. Never repeat unchanged boilerplate, raw file dumps, or meta-commentary ('I will now...', 'As requested...') in user responses; lead directly with the verified outcome and deliverable links.
4. Load at most `1-3` chained `SKILL.md` files (`<= 2,400` total skill tokens) matching the active task.
5. Audit output density before responding: every sentence and table cell must carry concrete, verifiable engineering facts.

## 5. Verification Gate
- `python3 -c 'import json; ...'`
