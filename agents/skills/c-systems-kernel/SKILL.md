---
name: c-systems-kernel
id: ISS-001
token_budget: 800
chain_with: [zig-comptime-allocators, virtual-memory-cow-slab, spatial-temporal-memory-mitigations]
description: "ISO C11/C17 kernel-grade systems programming, arena/slab lifetimes, indirect pointer manipulation, and UB elimination."
---
# `c-systems-kernel` (ISS-001)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ISO C11/C17 kernel-grade systems programming, arena/slab lifetimes, indirect pointer manipulation, and UB elimination.
- **Chain (`chain_with`)**: `zig-comptime-allocators` (ISS-004) -> `virtual-memory-cow-slab` (ISS-053) -> `spatial-temporal-memory-mitigations` (ISS-092) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Linus Indirect-Pointer Law: Use `node **pp = &head` to mutate linked structures without head/null special-case branches; keep functions `<= 40` lines and indentation `<= 3` levels.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Emit header (`.h`) + implementation (`.c`) in one pass with caller-owned storage buffers (`void *buf, size_t cap`) to eliminate heap fragmentation and hidden `malloc` failures.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Guard every allocation and stride product with `if (nmemb > SIZE_MAX / size) return -EOVERFLOW;` before `malloc`/`calloc`.
2. Ban `gets`, `strcpy`, `strcat`, `sprintf`, `atoi`; use `snprintf` with return-value truncation checks (`(size_t)n < cap`).
3. Prevent strict-aliasing UB (`ISO C11 6.5p7`) by type-punning exclusively via `memcpy`, never `(uint32_t *)float_ptr`.
4. Use Single-Exit `goto cleanup_label;` chains to release fds, locks, and arenas deterministically on every error path.
5. Initialize all stack variables at declaration and scrub secret buffers via `explicit_bzero` before scope exit.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -Wpedantic -Wconversion -Wshadow -fanalyzer -fsanitize=address,undefined`
