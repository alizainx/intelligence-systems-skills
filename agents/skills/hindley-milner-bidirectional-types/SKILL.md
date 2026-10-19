---
name: hindley-milner-bidirectional-types
id: ISS-072
token_budget: 800
chain_with: [ownership-borrow-region-checkers, lexer-pratt-lr-glr-parsers, haskell-ghc-laziness-types]
description: "Algorithm W / Constraint-based Hindley-Milner type inference, Bidirectional Typing (`Synth` vs `Check`), Row Polymorphism, and Pattern Exhaustiveness."
---
# `hindley-milner-bidirectional-types` (ISS-072)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Algorithm W / Constraint-based Hindley-Milner type inference, Bidirectional Typing (`Synth` vs `Check`), Row Polymorphism, and Pattern Exhaustiveness.
- **Chain (`chain_with`)**: `ownership-borrow-region-checkers` (ISS-073) -> `lexer-pratt-lr-glr-parsers` (ISS-071) -> `haskell-ghc-laziness-types` (ISS-031) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Milner Soundness & Level-Generalization Law: Well-typed programs cannot go wrong (Progress + Preservation); generalize unification variables (`?a`) into polymorphic `forall` schemes ONLY when their scope level exceeds the current `let`-depth (`level(?a) > current_level`) AND the right-hand side satisfies the Value Restriction.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Separate constraint generation from unification solving (or interleave via Bidirectional `infer(Gamma, e) => tau` and `check(Gamma, e, tau)`) so error diagnostics retain exact source spans and expected-vs-actual context.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enforce the Occurs Check (`occurs(var_id, rhs_type)`) in `unify()` to reject infinite cyclic types (`'a = 'a -> 'b`) with a clear diagnostic.
2. Propagate `Type::Error` poison seamlessly through unification (`unify(Type::Error, _) => Ok(())`) to suppress cascading secondary type errors.
3. Implement Maranget's usefulness matrix algorithm to prove `match` / `switch` pattern exhaustiveness and flag redundant arms.
4. Enforce coherence (zero overlapping orphan instances) on typeclass/trait resolution with bounded recursion depth to prevent solver divergence.
5. Verify type soundness by running type preservation checks after AST desugaring passes.

## 5. Verification Gate
- `cargo test --all-targets || pytest -q`
