---
name: kotlin-coroutines-multiplatform
id: ISS-016
token_budget: 800
chain_with: [java-low-latency-jvm, swift-arc-concurrency, dart-isolates-aot]
description: "Kotlin 2.0 structured coroutines (`CoroutineScope`/`Flow`), `@JvmInline value class` zero-boxing, and sealed algebraic state machines."
---
# `kotlin-coroutines-multiplatform` (ISS-016)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Kotlin 2.0 structured coroutines (`CoroutineScope`/`Flow`), `@JvmInline value class` zero-boxing, and sealed algebraic state machines.
- **Chain (`chain_with`)**: `java-low-latency-jvm` (ISS-015) -> `swift-arc-concurrency` (ISS-019) -> `dart-isolates-aot` (ISS-020) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Elizarov Structured Concurrency Law: Every coroutine launches inside a lexical `coroutineScope` or `supervisorScope`; never use `GlobalScope` or swallow `CancellationException` in generic `catch (e: Exception)` blocks.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `@JvmInline value class` for zero-allocation domain IDs/units and `StateFlow`/`SharedFlow` with explicit `BufferOverflow` policies for reactive pipelines.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Rethrow `if (e is CancellationException) throw e` inside any `runCatching` or `catch (Throwable)` block inside a `suspend` function.
2. Enforce exhaustive `when (state)` branches over `sealed interface` hierarchies with zero `else` catch-alls.
3. Ban `!!` non-null assertions in production paths; use `requireNotNull(x) { "msg" }` or safe `?:` elvis guards.
4. Dispatch blocking I/O exclusively on `Dispatchers.IO` and CPU reductions on `Dispatchers.Default`.
5. Keep `data class` properties `val` and use `kotlinx.collections.immutable` (`PersistentList`) across concurrent boundaries.

## 5. Verification Gate
- `kotlinc -progressive -Werror -Xjsr305=strict`
