---
name: swift-6-actor-isolation
id: ISS-019
token_budget: 700
chain_with: [rust-ownership-nostd, kotlin-coroutines-multiplatform, dart-isolates-aot]
description: "Swift 6 strict concurrency (`Sendable`, `actor` isolation), ARC deterministic reference management, and `Span`/`UnsafeBufferPointer` safety."
---
# `swift-6-actor-isolation` (ISS-019)

## 1. First-Principles Invariant
- Lattner Actor-Isolation & Value Law: Default to `struct` and `enum` value types with Copy-on-Write semantics; isolate shared mutable state inside `actor` types under `-strict-concurrency=complete`.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Break retain cycles deterministically using `[weak self]` in escaping closures and `unowned` only when lifetime dominance is proven.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Forbid force-unwrapping (`!`), `try!`, and `as!` in production modules; use `guard let` and typed `throws(DomainError)`.
2. Check `Task.checkCancellation()` inside compute loops and propagate structured concurrency via `withThrowingTaskGroup`.
3. Beware of actor reentrancy across `await` suspension points: re-validate actor invariants after every `await`.
4. Confine raw pointer arithmetic to scoped `withUnsafeBytes` / `withUnsafeMutableBufferPointer` closures without escaping pointers.
5. Mark cross-concurrency types explicitly `Sendable` and value-semantic.

## 4. Verification Gate
- `swift test -Xswiftc -strict-concurrency=complete -Xswiftc -warnings-as-errors`
