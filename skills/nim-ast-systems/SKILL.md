---
name: nim-ast-systems
id: ISS-011
token_budget: 700
chain_with: [c-systems-kernel, zig-comptime-allocators, d-systems-metaprogramming]
description: "Nim (`--mm:orc`/`arc`) deterministic memory management, hygienic AST macros, distinct types, and zero-overhead C/C++ codegen."
---
# `nim-ast-systems` (ISS-011)

## 1. First-Principles Invariant
- Rumpf ORC/ARC Deterministic Law: Compile with `--mm:orc` (or `--mm:arc` for hard real-time) and `{.raises: [].}` effect tracking so heap lifetimes and exception effects are statically resolved.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Use `distinct` types (`type Meter = distinct float64`) and `range[0..N]` subtypes to eliminate unit and index confusion at zero runtime cost.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Annotate performance-critical and FFI routines with `{.noSideEffect, raises: [], gcsafe.}` pragmas.
2. Use `defer:` blocks or custom `=destroy` hooks for deterministic file/socket/arena cleanup.
3. Avoid cyclic reference graphs under `--mm:arc` or break cycles explicitly with `cursor` pragmas (`{.cursor.}`).
4. Enable `--panics:on` and `-d:release -d:danger` only when explicit bounds checks (`if idx < a.len`) precede indexing.
5. Inspect generated C code in `nimcache/` when auditing ABI layout or SIMD vectorization.

## 4. Verification Gate
- `nim c --mm:orc --styleCheck:error --warningAsError:UnusedImport -r`
