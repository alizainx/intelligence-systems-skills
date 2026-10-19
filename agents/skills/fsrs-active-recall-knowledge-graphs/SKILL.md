---
name: fsrs-active-recall-knowledge-graphs
id: ISS-182
token_budget: 800
chain_with: [feynman-first-principles-reduction, polya-invariant-extremal-problem-solving, induction-contradiction-coq-lean-proofs]
description: "FSRS (Free Spaced Repetition Scheduler) DSR memory modeling, dependency-DAG curriculum sequencing, desirable-difficulty retrieval drills, and error-taxonomy loops."
---
# `fsrs-active-recall-knowledge-graphs` (ISS-182)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: FSRS (Free Spaced Repetition Scheduler) DSR memory modeling, dependency-DAG curriculum sequencing, desirable-difficulty retrieval drills, and error-taxonomy loops.
- **Chain (`chain_with`)**: `feynman-first-principles-reduction` (ISS-181) -> `polya-invariant-extremal-problem-solving` (ISS-186) -> `induction-contradiction-coq-lean-proofs` (ISS-185) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bjork Desirable-Difficulty & Prerequisite-DAG Law: Passive re-reading creates an illusion of competence with near-zero retention; structure mastery as a directed acyclic prerequisite graph $G = (V, E)$ where node $v$ unlocks only after all parent prerequisites achieve verified retrieval stability $S$, scheduled via the FSRS power-law forgetting curve $R(t, S) = (1 + F \cdot t / S)^C$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Design atomic, minimum-information-principle prompts testing: (1) Why an invariant is necessary, (2) Complexity/failure boundary, and (3) Fault diagnosis on a broken snippet.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Interleave problem types across related skills (`Interleaved Practice`) so the learner must first classify *which* model/algorithm applies before executing it.
2. Enforce Productive Failure: attempt retrieval or derivation from scratch before consulting reference solutions.
3. Log every mistake in a structured Error Ledger recording the exact flawed mental model and the discriminative cue that prevents repeat failure.
4. Require progressive implementation milestones (`Tier 1: Read/Trace -> Tier 2: Fill Core Invariant -> Tier 3: Build from Blank File under Time Constraint`).
5. Verify mastery via closed-book synthesis of a working artifact passing all edge-case tests.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
