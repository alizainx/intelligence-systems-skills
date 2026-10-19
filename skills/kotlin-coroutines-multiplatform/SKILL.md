---
name: kotlin-coroutines-multiplatform
id: ISS-016
token_budget: 700
chain_with: [java-low-latency-jvm, swift-6-actor-isolation, dart-isolates-aot]
description: "Kotlin 2.0 structured coroutines (`CoroutineScope`/`Flow`), `@JvmInline value class` zero-boxing, and sealed algebraic state machines."
---
# `kotlin-coroutines-multiplatform` (ISS-016)

## 1. First-Principles Invariant
- Elizarov Structured Concurrency Law: Every coroutine launches inside a lexical `coroutineScope` or `supervisorScope`; never use `GlobalScope` or swallow `CancellationException` in generic `catch (e: Exception)` blocks.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `@JvmInline value class` for zero-allocation domain IDs/units and `StateFlow`/`SharedFlow` with explicit `BufferOverflow` policies for reactive pipelines.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Rethrow `if (e is CancellationException) throw e` inside any `runCatching` or `catch (Throwable)` block inside a `suspend` function.
2. Enforce exhaustive `when (state)` branches over `sealed interface` hierarchies with zero `else` catch-alls.
3. Ban `!!` non-null assertions in production paths; use `requireNotNull(x) { "msg" }` or safe `?:` elvis guards.
4. Dispatch blocking I/O exclusively on `Dispatchers.IO` and CPU reductions on `Dispatchers.Default`.
5. Keep `data class` properties `val` and use `kotlinx.collections.immutable` (`PersistentList`) across concurrent boundaries.

## 4. Verification Gate
- `kotlinc -progressive -Werror -Xjsr305=strict`
