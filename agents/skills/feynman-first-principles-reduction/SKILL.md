---
name: feynman-first-principles-reduction
id: ISS-181
token_budget: 800
chain_with: [fsrs-active-recall-knowledge-graphs, induction-contradiction-coq-lean-proofs, musk-five-step-deletion-engine]
description: "Feynman First-Principles Deconstruction: stripping jargon to axiomatic ground truths, dimensional scaling laws, minimal toy implementations, and edge-case falsification."
---
# `feynman-first-principles-reduction` (ISS-181)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Feynman First-Principles Deconstruction: stripping jargon to axiomatic ground truths, dimensional scaling laws, minimal toy implementations, and edge-case falsification.
- **Chain (`chain_with`)**: `fsrs-active-recall-knowledge-graphs` (ISS-182) -> `induction-contradiction-coq-lean-proofs` (ISS-185) -> `musk-five-step-deletion-engine` (ISS-192) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Feynman Constructive-Understanding Law: 'What I cannot create, I do not understand' — never accept buzzword or analogy-by-authority explanations; reduce every technical concept to: (1) its irreducible conservation/mathematical axioms, (2) a minimal `< 50`-line zero-dependency reference implementation from scratch, and (3) the exact boundary regime where the model breaks down.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Test comprehension by explaining the mechanism at three levels without jargon: physical/geometric invariant -> exact equation/state machine -> concrete numerical trace on a 3-element toy input.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Separate Definitions (tautologies chosen by convention) from Empirical Laws / Theorems (statements requiring proof or experimental falsification).
2. Perform Buckingham $\Pi$ dimensional and asymptotic limit checks on every formula: inspect behavior as parameters approach $0$, $\infty$, and critical thresholds.
3. Identify the exact bottleneck or contradiction in the prior paradigm that forced this concept or algorithm to be invented.
4. Construct a minimal counterexample demonstrating what goes wrong when each assumption of the theorem/system is dropped.
5. Verify the toy implementation by running it and checking output invariants directly.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
