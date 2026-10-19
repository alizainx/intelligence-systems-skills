---
name: javascript-v8-eventloop
id: ISS-022
token_budget: 800
chain_with: [typescript-sound-types, accessibility-tree-dom-distillation, wasm-llvm-ir-lowering]
description: "JavaScript ES2024+ V8 hidden-class (monomorphic IC) optimization, microtask/event-loop scheduling, AbortController, and TypedArrays."
---
# `javascript-v8-eventloop` (ISS-022)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: JavaScript ES2024+ V8 hidden-class (monomorphic IC) optimization, microtask/event-loop scheduling, AbortController, and TypedArrays.
- **Chain (`chain_with`)**: `typescript-sound-types` (ISS-023) -> `accessibility-tree-dom-distillation` (ISS-121) -> `wasm-llvm-ir-lowering` (ISS-050) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Eich/V8 Hidden-Class Law: Initialize all object properties in identical order inside constructors (`Object.seal`/`Object.freeze` for configs) so V8 inline caches stay monomorphic and never deoptimize to dictionary mode.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Propagate `AbortSignal` (`AbortController`) through every `fetch()`, stream pipeline (`stream/promises.pipeline`), and timer so cancelled operations free closures immediately.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use strict equality (`===`, `!==`), `Object.hasOwn(obj, key)`, and `Map`/`Set` (preventing `__proto__` prototype pollution).
2. Never block the event loop with catastrophic backtracking regexes or synchronous `fs.*Sync` / large `JSON.parse` on main thread.
3. Handle every Promise rejection via `try/await` or `Promise.allSettled`; never leave floating unhandled promises.
4. Use `Uint8Array` / `DataView` / `ArrayBuffer` for binary framing instead of string concatenation.
5. Sanitize DOM insertions via `textContent` or trusted sanitizers — never raw `innerHTML` on untrusted strings.

## 5. Verification Gate
- `node --check && node --test`
