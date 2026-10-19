---
name: z3-angr-symbolic-concolic-execution
id: ISS-088
token_budget: 800
chain_with: [mba-control-flow-deobfuscation, libfuzzer-afl-sanitizer-harnesses, translation-validation-self-hosting]
description: "SMT bitvector/array constraint solving (Z3), symbolic & concolic execution, path-explosion mitigation (veritesting), and vulnerability/input synthesis."
---
# `z3-angr-symbolic-concolic-execution` (ISS-088)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: SMT bitvector/array constraint solving (Z3), symbolic & concolic execution, path-explosion mitigation (veritesting), and vulnerability/input synthesis.
- **Chain (`chain_with`)**: `mba-control-flow-deobfuscation` (ISS-087) -> `libfuzzer-afl-sanitizer-harnesses` (ISS-096) -> `translation-validation-self-hosting` (ISS-080) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Bitvector Exactness Law: Model machine arithmetic in SMT using exact fixed-width bitvectors (`BitVec(32)`, `BitVec(64)` with `ULT`/`SLT`, `LShR`/`AShR`, `ZeroExt`/`SignExt`) rather than unbounded mathematical integers (`Int`) so modular wrap-around and signed-overflow edge cases are captured exactly.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Prevent path explosion in loops and string/hash routines by combining static region merging (Veritesting `ITE` expressions), loop trip bounding, and function summaries for libc routines (`memcpy`, `strlen`, `memcmp`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Concretize symbolic memory pointers when their feasible address range exceeds a small threshold (`> 64` targets) while keeping pointed-to data symbolic.
2. Synthesize exploit/reachability inputs by asserting reachability of the target sink plus the bug condition (`index >= buf_size` or `alloc_count * elem_size < alloc_count`).
3. Use incremental solving (`solver.push()` / `solver.pop()`) and unsat cores when exploring branching execution trees.
4. Always replay every SMT-synthesized concrete input against the real compiled native binary to confirm zero model-mismatch false positives.
5. Combine concolic execution with coverage-guided fuzzing to solve magic-byte and checksum roadblocks.

## 5. Verification Gate
- `python3 -c 'import struct; ...'`
