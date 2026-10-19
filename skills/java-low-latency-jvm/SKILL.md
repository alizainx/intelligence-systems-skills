---
name: java-low-latency-jvm
id: ISS-015
token_budget: 700
chain_with: [kotlin-coroutines-multiplatform, scala-typelevel-akka, roofline-ilp-simd-optimization]
description: "Java 21/25 LTS virtual threads, ZGC/Generational GC tuning, Panama Foreign Function & Memory API, and mechanical-sympathy records."
---
# `java-low-latency-jvm` (ISS-015)

## 1. First-Principles Invariant
- Gosling/Thompson Mechanical-Sympathy Law: Model domain messages as immutable `record` and `sealed interface` hierarchies; eliminate allocation churn in hot loops using primitive arrays or `java.lang.foreign.Arena` off-heap segments.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use Virtual Threads (`Executors.newVirtualThreadPerTaskExecutor()`) with `StructuredTaskScope` for blocking I/O and replace `synchronized` blocks around I/O with `ReentrantLock` to prevent carrier-thread pinning.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Close every `AutoCloseable` resource (`Arena`, `Connection`, `Stream`, `Socket`) via `try-with-resources`.
2. Enforce null safety at boundaries via `Objects.requireNonNull(arg, "arg")` and avoid returning `null` collections.
3. Override `equals` and `hashCode` together (or use `record`) and never mutate keys stored in `HashMap`/`HashSet`.
4. Bound all queues (`ArrayBlockingQueue`) and thread pools to enforce explicit backpressure under load.
5. Use `VarHandle` or `AtomicLongFieldUpdater` instead of boxed `AtomicReference<Long>` in high-throughput counters.

## 4. Verification Gate
- `javac -Xlint:all -Werror && java -XX:+UseZGC -ea`
