---
name: scala-typelevel-akka
id: ISS-017
token_budget: 800
chain_with: [haskell-ghc-laziness-types, ocaml-modules-effects, java-low-latency-jvm]
description: "Scala 3 opaque types, given/using typeclasses, pure effect systems (Cats Effect / ZIO), and tail-recursive immutable algorithms."
---
# `scala-typelevel-akka` (ISS-017)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Scala 3 opaque types, given/using typeclasses, pure effect systems (Cats Effect / ZIO), and tail-recursive immutable algorithms.
- **Chain (`chain_with`)**: `haskell-ghc-laziness-types` (ISS-031) -> `ocaml-modules-effects` (ISS-032) -> `java-low-latency-jvm` (ISS-015) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Odersky Type-Soundness Law: Use Scala 3 `opaque type` aliases for zero-boxing domain invariants and `@tailrec` on recursive loops so stack frames compile to constant-space `O(1)` jumps.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Model errors explicitly as `Either[DomainError, A]` or typed ZIO/IO channels; forbid throwing unchecked exceptions or using `null`/`var` in domain logic.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enable `-Wunused:all -Wvalue-discard -Wnonunit-statement -Yexplicit-nulls -Werror` in `scalacOptions`.
2. Guarantee resource safety across async cancellation using `Resource.make(acquire)(release)` or `ZIO.acquireRelease`.
3. Avoid implicit conversions (`Conversion[A, B]`); use explicit extension methods and `given`/`using` typeclass instances.
4. Use `Vector` or `ArraySeq` instead of `List` when random access or cache-local iteration is required.
5. Verify pattern match exhaustivity over `enum` ADTs with zero `@unchecked` suppressions.

## 5. Verification Gate
- `scala-cli compile --scala 3 -Werror -Wvalue-discard -Yexplicit-nulls`
