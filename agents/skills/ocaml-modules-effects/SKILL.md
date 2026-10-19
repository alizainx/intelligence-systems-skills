---
name: ocaml-modules-effects
id: ISS-032
token_budget: 800
chain_with: [hindley-milner-bidirectional-types, haskell-ghc-laziness-types, rust-ownership-nostd]
description: "OCaml 5.x algebraic effects, multicore domains, functors/signature abstraction, tail-modulo-cons (`[@tail_mod_cons]`), and unboxed floats."
---
# `ocaml-modules-effects` (ISS-032)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: OCaml 5.x algebraic effects, multicore domains, functors/signature abstraction, tail-modulo-cons (`[@tail_mod_cons]`), and unboxed floats.
- **Chain (`chain_with`)**: `hindley-milner-bidirectional-types` (ISS-072) -> `haskell-ghc-laziness-types` (ISS-031) -> `rust-ownership-nostd` (ISS-003) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Leroy Module Abstraction & Unboxed-Float Law: Hide concrete representation types behind `.mli` module signatures (`type t`) so invariants can only be constructed through verified module functions.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Annotate recursive functions with `[@tailcall]` or `[@tail_mod_cons]` so list and tree transformations run in `O(1)` stack space without `Stack_overflow`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Ensure every `.ml` module has a matching `.mli` interface file with explicit type signatures.
2. Return `('a, error) result` (`Ok`/`Error`) with `let*` binding operators (`Result.bind`) for expected domain errors.
3. Keep `float array` blocks unboxed and avoid polymorphic comparison (`=`, `<`) on abstract or cyclic structures (`Int.equal`, `String.equal`).
4. Use `Fun.protect ~finally:(fun () -> ...)` to guarantee descriptor and lock cleanup.
5. Synchronize OCaml 5 multicore `Domain` workers via `Atomic.t` or effect-based schedulers (`Eio`/`Domainslib`).

## 5. Verification Gate
- `dune build @all @runtest --profile=release`
