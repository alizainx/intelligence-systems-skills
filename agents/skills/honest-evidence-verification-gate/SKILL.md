---
name: honest-evidence-verification-gate
id: ISS-200
token_budget: 800
chain_with: [ten-point-zero-defect-precommit-gate, skill-graph-chaining-router, ablation-power-p-hacking-audit]
description: "Final Autonomous Verification & Truth Gate: strict separation of verified evidence from assumptions, 6-stage QA validation, and transparent status classification."
---
# `honest-evidence-verification-gate` (ISS-200)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Final Autonomous Verification & Truth Gate: strict separation of verified evidence from assumptions, 6-stage QA validation, and transparent status classification.
- **Chain (`chain_with`)**: `ten-point-zero-defect-precommit-gate` (ISS-196) -> `skill-graph-chaining-router` (ISS-195) -> `ablation-power-p-hacking-audit` (ISS-190) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Feynman Scientific-Integrity & Evidence Gate Law: 'The first principle is that you must not fool yourself — and you are the easiest person to fool.' Never claim a program compiled, a test passed, a race condition was fixed, or a benchmark improved without actually executing the verification command and observing exit code `0` and concrete telemetry.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Classify every technical deliverable at completion using one of four truthful states backed by command output: `VERIFIED` (compiled + unit/boundary/adversarial tests executed and passed), `PARTIALLY VERIFIED` (core logic verified; hardware/external target unavailable and explicitly noted), `NOT EXECUTED` (static environment limitation), or `FAILED`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Execute orthogonal verification whenever possible: pair Static Verification (compiler `-Werror`, typechecker, static analyzer) with Dynamic Verification (unit tests, boundary cases, property/sanitizer runs).
2. Verify the negative test: confirm that your test or assertion actually catches the bug when the guard is removed.
3. Audit generated files on disk (`ls -lh`, `zipfile.testzip()`, JSON/YAML schema parse, syntax check) before presenting any file deliverable to the user.
4. Never extrapolate unverified numbers, fabricate benchmark speedups, or hide residual edge-case limitations.
5. Close every task with a concise, scannable summary of verified invariants, executed checks, and direct artifacts.

## 5. Verification Gate
- `python3 -c 'import json, zipfile; ...'`
