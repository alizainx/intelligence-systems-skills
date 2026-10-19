---
name: typescript-sound-types
id: ISS-023
token_budget: 700
chain_with: [javascript-v8-eventloop, accessibility-tree-dom-distillation, zero-injection-context-parsers]
description: "TypeScript 5.x strict soundness (`noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`), branded types, and discriminated unions."
---
# `typescript-sound-types` (ISS-023)

## 1. First-Principles Invariant
- Hejlsberg Soundness Law: Treat external I/O (`JSON.parse`, `fetch`, `process.env`, DOM inputs) as `unknown` and parse into branded/discriminated domain types before execution.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Encode state machines as discriminated unions (`type State = { status: 'ok'; data: T } | { status: 'err'; error: E }`) checked with an exhaustive `assertNever(x: never): never` helper.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Enforce `strict: true`, `noUncheckedIndexedAccess: true`, `exactOptionalPropertyTypes: true`, and `noImplicitOverride: true`.
2. Ban `any`, `@ts-ignore`, and unchecked `as T` casts; use type-predicate functions (`x is ValidPayload`) or schema validators.
3. Use branded types (`type UserId = string & { readonly __brand: unique symbol }`) to prevent primitive ID mixups.
4. Mark readonly input arrays as `readonly T[]` and object properties `readonly` to prevent accidental mutation.
5. Prefer `satisfies ConfigType` over broad type annotations to preserve literal type inference.

## 4. Verification Gate
- `tsc --noEmit --strict --noUncheckedIndexedAccess --exactOptionalPropertyTypes`
