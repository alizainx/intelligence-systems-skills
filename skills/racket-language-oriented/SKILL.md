---
name: racket-language-oriented
id: ISS-038
token_budget: 700
chain_with: [scheme-continuations-hygiene, hindley-milner-bidirectional-types, lexer-pratt-lr-glr-parsers]
description: "Racket language-oriented programming (`#lang`), Typed Racket occurrence typing, higher-order behavioral contracts (`->i`), and custodians."
---
# `racket-language-oriented` (ISS-038)

## 1. First-Principles Invariant
- Felleisen Behavioral-Contract & Custodian Law: Enforce module boundaries with blame-tracking contracts (`(provide (contract-out ...))`) and bound untrusted/subtask resources (threads, ports, memory) inside a hierarchical `custodian`.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `#lang typed/racket` with occurrence typing (`(: valid? (-> Any Boolean : ValidType))`) or `syntax/parse` with syntax classes for precise compile-time DSL error reporting.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Wrap every resource allocation or untrusted evaluation inside `(parameterize ([current-custodian sub-cust]) ...)` and call `(custodian-shutdown-all sub-cust)` on completion.
2. Attach syntax-class annotations (`~var id identifier`) in `syntax/parse` macros to produce source-located compile errors.
3. Use synchronization events (`sync`, `choice-evt`, `handle-evt`, `alarm-evt`) for composable concurrent multiplexing.
4. Declare structs `#:transparent` or `#:prefab` only when structural equality and serialization are intended.
5. Avoid crossing Typed/Untyped Racket boundaries inside tight inner loops (contract-wrapping overhead).

## 4. Verification Gate
- `raco make && raco test .`
