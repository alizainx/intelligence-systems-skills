---
name: clojure-persistent-stm
id: ISS-039
token_budget: 800
chain_with: [java-low-latency-jvm, scala-typelevel-akka, common-lisp-clos-macros]
description: "Clojure 32-way persistent HAMT data structures, Transducers, STM (`dosync`/`ref`), `core.async` bounded channels, and zero-reflection JVM."
---
# `clojure-persistent-stm` (ISS-039)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Clojure 32-way persistent HAMT data structures, Transducers, STM (`dosync`/`ref`), `core.async` bounded channels, and zero-reflection JVM.
- **Chain (`chain_with`)**: `java-low-latency-jvm` (ISS-015) -> `scala-typelevel-akka` (ISS-017) -> `common-lisp-clos-macros` (ISS-036) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Hickey Epochal-Time & Value Law: Separate identity (`atom`/`ref`/`agent`) from immutable state (32-way branching PersistentVector/PersistentHashMap); compose collection transformations via allocation-free Transducers (`(transduce xform rf init coll)`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enable `(set! *warn-on-reflection* true)` and `(set! *unchecked-math* :warn-on-boxed)` in every namespace and add type hints (`^String`, `^long`) so JVM dispatch is 100% direct (`0` reflection calls).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Keep `swap!` and `dosync` (`alter`/`commute`) update functions 100% pure and side-effect-free because CAS/STM retries may execute them multiple times.
2. Avoid lazy-sequence chunking leaks (`dorun`/`doall` inside `with-open`) by realizing streams or using `eduction`/`transduce` before closing resources.
3. Never perform blocking I/O inside `core.async/go` blocks (fixed thread pool); use `core.async/thread` for blocking calls.
4. Validate external map schemas at system edges via `clojure.spec.alpha` or `Malli`.
5. Use `transient` / `persistent!` batching when building large collections in tight local loops.

## 5. Verification Gate
- `clojure -M -e "(set! *warn-on-reflection* true) (require 'module)"`
