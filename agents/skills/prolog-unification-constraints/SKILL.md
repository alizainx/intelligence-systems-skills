---
name: prolog-unification-constraints
id: ISS-040
token_budget: 800
chain_with: [z3-angr-symbolic-concolic-execution, induction-contradiction-coq-lean-proofs, ltl-mission-planning-contingencies]
description: "ISO/SWI-Prolog Horn-clause unification, CLP(FD)/CLP(Q) constraint logic programming, tabling (`:- table`), and steadfast predicates."
---
# `prolog-unification-constraints` (ISS-040)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ISO/SWI-Prolog Horn-clause unification, CLP(FD)/CLP(Q) constraint logic programming, tabling (`:- table`), and steadfast predicates.
- **Chain (`chain_with`)**: `z3-angr-symbolic-concolic-execution` (ISS-088) -> `induction-contradiction-coq-lean-proofs` (ISS-185) -> `ltl-mission-planning-contingencies` (ISS-133) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Kowalski `Algorithm = Logic + Control` Law: Write steadfast, pure relational predicates using `dif/2` and `clpfd` (`#=` / `#<` / `ins` / `label/1`) instead of impure `!` (cut) or `is/2` arithmetic that fails on uninstantiated variables.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Add `:- table pred/N.` (SLG resolution memoization) to recursive graph and grammar predicates to guarantee polynomial termination and eliminate infinite left-recursion.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Order clause goals as: (1) finite-domain constraints (`#=`, `#<`), (2) structural unification, (3) recursive subgoals, and (4) `labeling([ff], Vars)` last.
2. Use green cuts (`!`) only after mutually exclusive guard conditions, or replace with `if_` / `-> ;` so queries remain steadfast when output arguments are pre-bound.
3. Ensure first-argument indexing on multi-clause predicates for `O(1)` hash lookup.
4. Use Definite Clause Grammars (`-->`) with `phrase_from_file/2` for lazy, memory-mapped stream parsing.
5. Enable `:- set_prolog_flag(occurs_check, error).` when cyclic rational trees must be rejected.

## 5. Verification Gate
- `swipl -g run_tests -t halt`
