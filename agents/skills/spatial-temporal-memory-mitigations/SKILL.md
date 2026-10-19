---
name: spatial-temporal-memory-mitigations
id: ISS-092
token_budget: 800
chain_with: [c-systems-kernel, rust-ownership-nostd, libfuzzer-afl-sanitizer-harnesses]
description: "Elimination of spatial (OOB read/write, integer wrap) and temporal (Use-After-Free, double-free, uninitialized read) memory vulnerabilities."
---
# `spatial-temporal-memory-mitigations` (ISS-092)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Elimination of spatial (OOB read/write, integer wrap) and temporal (Use-After-Free, double-free, uninitialized read) memory vulnerabilities.
- **Chain (`chain_with`)**: `c-systems-kernel` (ISS-001) -> `rust-ownership-nostd` (ISS-003) -> `libfuzzer-afl-sanitizer-harnesses` (ISS-096) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Spatial-Temporal Completeness Law: A memory access `*p` is safe iff (1) Spatial: `base(p) <= p && p + sizeof(*p) <= base(p) + size(p)` with overflow-checked arithmetic, and (2) Temporal: the allocation epoch of `p` equals the live epoch of the underlying storage (`epoch(p) == current_epoch(slot)`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Replace raw C/C++ pointers in complex object graphs with generational arena handles (`struct Handle { uint32_t idx; uint32_t gen; }`) or Rust borrow-checked lifetimes so Use-After-Free (`CWE-416`) and Double-Free (`CWE-415`) become deterministically impossible.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Check `count > SIZE_MAX / sizeof(T)` and `offset > buf_len || len > buf_len - offset` (subtraction form, never `offset + len > buf_len` which wraps!) on every buffer slice.
2. Nullify pointers immediately after `free(p); p = NULL;` and poison freed slots in custom allocators.
3. Compile native binaries with full exploit mitigations: `-fstack-protector-strong -D_FORTIFY_SOURCE=3 -fPIE -pie -Wl,-z,relro,-z,now,-z,noexecstack` and `-ftrivial-auto-var-init=zero`.
4. Never pass non-literal strings as the format argument to `printf`/`syslog` (`syslog(LOG_ERR, "%s", msg)` — prevents `CWE-134` format-string write-what-where).
5. Verify zero spatial/temporal defects under `ASan`, `UBSan`, and `MSan`.

## 5. Verification Gate
- `gcc -std=c11 -O2 -fstack-protector-strong -D_FORTIFY_SOURCE=3 -fsanitize=address,undefined -Wall -Wextra -Werror`
