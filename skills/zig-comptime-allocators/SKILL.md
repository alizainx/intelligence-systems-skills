---
name: zig-comptime-allocators
id: ISS-004
token_budget: 700
chain_with: [c-systems-kernel, uefi-limine-multiboot, elf-pe-macho-linker-relocations]
description: "Zig explicit allocator injection, comptime generic verification, errdefer deterministic cleanup, and C ABI interoperability."
---
# `zig-comptime-allocators` (ISS-004)

## 1. First-Principles Invariant
- Kelley Explicit Control-Flow Law: Zero hidden allocations, zero hidden control flow, zero preprocessor macros; every allocation accepts an explicit `std.mem.Allocator` parameter.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Pair every fallible resource acquisition immediately with `defer` (unconditional) or `errdefer` (on error return) on the very next line.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Bound all slices (`[]T`) and sentinel-terminated pointers (`[:0]const u8`); never index many-item pointers (`[*]T`) without an explicit length guard.
2. Use `comptime` assertions (`comptime { std.debug.assert(@sizeOf(Header) == 32); }`) to verify packed struct layouts and alignments.
3. Prefer `std.heap.ArenaAllocator` or `std.heap.FixedBufferAllocator` for request-scoped and freestanding kernel lifetimes.
4. Handle all error union payloads (`!T`) exhaustively via `try`, `catch |err| switch (err)`, without discarding error diagnostics.
5. Verify C ABI structs with `extern struct` and explicit bit-widths (`u8`, `u16`, `u32`, `u64`, `usize`).

## 4. Verification Gate
- `zig test -O ReleaseSafe && zig build -Doptimize=ReleaseSafe`
