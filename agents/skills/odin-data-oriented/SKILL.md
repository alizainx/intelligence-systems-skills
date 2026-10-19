---
name: odin-data-oriented
id: ISS-012
token_budget: 800
chain_with: [zig-comptime-allocators, c-systems-kernel, glsl-hlsl-gpu-shaders]
description: "Odin data-oriented programming, `#soa` structure-of-arrays, explicit context.allocator/temp_allocator, and SIMD matrix types."
---
# `odin-data-oriented` (ISS-012)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Odin data-oriented programming, `#soa` structure-of-arrays, explicit context.allocator/temp_allocator, and SIMD matrix types.
- **Chain (`chain_with`)**: `zig-comptime-allocators` (ISS-004) -> `c-systems-kernel` (ISS-001) -> `glsl-hlsl-gpu-shaders` (ISS-046) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bill/Acton Data-Oriented Law: Transform AoS collections into `#soa` slices (`#soa[]Particle`) and manage memory via explicit `context.allocator` and per-frame `context.temp_allocator` resets.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Return multiple values (`res, ok := parse(buf)` or explicit error enums) and pair allocations immediately with `defer delete(buf)`.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Call `free_all(context.temp_allocator)` at well-defined frame or request boundaries to prevent arena leaks.
2. Use `#bounds_check` and `#type_assert` across all untrusted buffer parsing paths.
3. Use native `matrix[4, 4]f32` and `#simd[8]f32` types for vectorized geometry and physics kernels.
4. Enforce exhaustive `switch` statements over unions and enums without silent `case:` fallbacks.
5. Audit leaks and bad frees in tests using `mem.Tracking_Allocator`.

## 5. Verification Gate
- `odin test . -vet -strict-style -o:speed`
