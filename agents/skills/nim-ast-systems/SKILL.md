---
name: nim-ast-systems
id: ISS-011
token_budget: 800
chain_with: [c-systems-kernel, zig-comptime-allocators, d-systems-metaprogramming]
description: "Nim (`--mm:orc`/`arc`) deterministic memory management, hygienic AST macros, distinct types, and zero-overhead C/C++ codegen."
---
# `nim-ast-systems` (ISS-011)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Nim (`--mm:orc`/`arc`) deterministic memory management, hygienic AST macros, distinct types, and zero-overhead C/C++ codegen.
- **Chain (`chain_with`)**: `c-systems-kernel` (ISS-001) -> `zig-comptime-allocators` (ISS-004) -> `d-systems-metaprogramming` (ISS-010) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Rumpf ORC/ARC Deterministic Law: Compile with `--mm:orc` (or `--mm:arc` for hard real-time) and `{.raises: [].}` effect tracking so heap lifetimes and exception effects are statically resolved.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `distinct` types (`type Meter = distinct float64`) and `range[0..N]` subtypes to eliminate unit and index confusion at zero runtime cost.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Annotate performance-critical and FFI routines with `{.noSideEffect, raises: [], gcsafe.}` pragmas.
2. Use `defer:` blocks or custom `=destroy` hooks for deterministic file/socket/arena cleanup.
3. Avoid cyclic reference graphs under `--mm:arc` or break cycles explicitly with `cursor` pragmas (`{.cursor.}`).
4. Enable `--panics:on` and `-d:release -d:danger` only when explicit bounds checks (`if idx < a.len`) precede indexing.
5. Inspect generated C code in `nimcache/` when auditing ABI layout or SIMD vectorization.

## 5. Verification Gate
- `nim c --mm:orc --styleCheck:error --warningAsError:UnusedImport -r`
