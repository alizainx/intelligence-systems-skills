---
name: dart-isolates-aot
id: ISS-020
token_budget: 800
chain_with: [typescript-sound-types, kotlin-coroutines-multiplatform, swift-arc-concurrency]
description: "Dart 3 sound null-safety, exhaustive sealed classes/patterns, Isolate.run zero-copy message passing, and AOT native compilation."
---
# `dart-isolates-aot` (ISS-020)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Dart 3 sound null-safety, exhaustive sealed classes/patterns, Isolate.run zero-copy message passing, and AOT native compilation.
- **Chain (`chain_with`)**: `typescript-sound-types` (ISS-023) -> `kotlin-coroutines-multiplatform` (ISS-016) -> `swift-arc-concurrency` (ISS-019) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bak/Larsen Isolate Share-Nothing Law: Execute CPU-intensive parsing, cryptography, and image processing inside `Isolate.run(() => ...)` and transfer large payloads via `TransferableTypedData` (`O(1)` move).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Model domain states with `sealed class` hierarchies and pattern-matching switch expressions (`switch (event) { ... }`) for compiler-verified exhaustiveness.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Enable `strict-casts: true`, `strict-inference: true`, and `strict-raw-types: true` in `analysis_options.yaml`.
2. Cancel every `StreamSubscription` and close every `StreamController` / `HttpClient` in `dispose()` or `finally`.
3. Never use `unawaited` Futures without an explicit `.onError` handler or `Completer` error forwarding.
4. Avoid `dynamic` and `late` variables unless initialized before first read by construction.
5. Use typed data views (`Uint8List`, `Float64List`) for contiguous numerical and binary protocol buffers.

## 5. Verification Gate
- `dart analyze --fatal-infos --fatal-warnings && dart test`
