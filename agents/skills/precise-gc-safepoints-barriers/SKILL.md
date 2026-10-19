---
name: precise-gc-safepoints-barriers
id: ISS-079
token_budget: 800
chain_with: [wasm-llvm-ir-lowering, java-low-latency-jvm, go-concurrent-runtime]
description: "Generational/Concurrent Garbage Collectors, Tri-Color Marking invariants, SATB/Dijkstra Write Barriers, compiler stackmaps/safepoints, and FFI pinning."
---
# `precise-gc-safepoints-barriers` (ISS-079)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Generational/Concurrent Garbage Collectors, Tri-Color Marking invariants, SATB/Dijkstra Write Barriers, compiler stackmaps/safepoints, and FFI pinning.
- **Chain (`chain_with`)**: `wasm-llvm-ir-lowering` (ISS-050) -> `java-low-latency-jvm` (ISS-015) -> `go-concurrent-runtime` (ISS-014) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Dijkstra/Yuasa Tri-Color Marking Invariant: During concurrent or incremental tracing, a Black (scanned) object may never point directly to a White (unvisited) object without an intervening Grey path; enforce this via a Write Barrier (`shade(new_target)` on insertion or Snapshot-At-The-Beginning `shade(old_target)` on overwrite).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Emit compiler stackmaps at every GC safepoint (call sites and loop back-edges) identifying exact stack offsets and registers holding managed object pointers.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never pass unpinned moving-GC heap pointers across C FFI boundaries; either pin the object (`Pin`), copy to off-heap memory, or pass an opaque handle table index.
2. Record cross-generational pointer stores (`Old -> Young`) in a Card Table (`card_table[obj_addr >> 9] = DIRTY_BYTE`) via a 2-instruction shift-store write barrier.
3. Forward all interior or root pointers deterministically during copying/compacting evacuations and overwrite evacuated regions with `0xdeadbeef` in debug mode.
4. Ensure every managed thread polls its thread-local safepoint page (`test eax, [r15 + safepoint_offset]`) on loop back-edges and blocks before native->managed transitions during STW phases.
5. Stress-test GC correctness with `GC_STRESS=1` (triggering a full moving collection at every allocation site).

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
