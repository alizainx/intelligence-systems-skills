---
name: haskell-ghc-laziness-types
id: ISS-031
token_budget: 800
chain_with: [hindley-milner-bidirectional-types, ocaml-modules-effects, scala-typelevel-akka]
description: "GHC Haskell strictness control (`BangPatterns`/`StrictData`), GADTs/type families, STM concurrency, and fusion/space-leak elimination."
---
# `haskell-ghc-laziness-types` (ISS-031)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: GHC Haskell strictness control (`BangPatterns`/`StrictData`), GADTs/type families, STM concurrency, and fusion/space-leak elimination.
- **Chain (`chain_with`)**: `hindley-milner-bidirectional-types` (ISS-072) -> `ocaml-modules-effects` (ISS-032) -> `scala-typelevel-akka` (ISS-017) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Peyton Jones Space-Leak Elimination Law: Enable `{-# LANGUAGE StrictData #-}`, fold strictly with `Data.List.foldl'` (never lazy `foldl`), and represent text/binary payloads via `Data.Text` and `Data.ByteString` (never `[Char]`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Parse, don't validate: make illegal states unrepresentable using `newtype`, GADTs, and smart constructors returning `Either DomainError Validated`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Ban partial functions (`head`, `tail`, `init`, `last`, `fromJust`, `read`, `!!`, `error`, `undefined`) in total code.
2. Protect resource acquisition against asynchronous exceptions via `Control.Exception.bracket` or `ResourceT`.
3. Coordinate shared concurrent state via `Control.Concurrent.STM` (`TVar`/`TBQueue`) for composable, deadlock-free atomic transactions.
4. Unbox primitive fields (`{-# UNPACK #-} !Int`) in high-frequency heap records.
5. Compile with `-Wall -Wcompat -Wincomplete-uni-patterns -Wincomplete-record-updates -Widentities -Werror`.

## 5. Verification Gate
- `ghc -O2 -Wall -Werror -Wincomplete-uni-patterns -Wincomplete-record-updates`
