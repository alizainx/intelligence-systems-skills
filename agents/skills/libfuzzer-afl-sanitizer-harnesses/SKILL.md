---
name: libfuzzer-afl-sanitizer-harnesses
id: ISS-096
token_budget: 800
chain_with: [length-prefixed-binary-parsers, z3-angr-symbolic-concolic-execution, spatial-temporal-memory-mitigations]
description: "Coverage-guided fuzzing (`libFuzzer`, `AFL++`, `cargo-fuzz`), structure-aware grammar/protobuf mutators, sanitizer dictionaries, and differential invariants."
---
# `libfuzzer-afl-sanitizer-harnesses` (ISS-096)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Coverage-guided fuzzing (`libFuzzer`, `AFL++`, `cargo-fuzz`), structure-aware grammar/protobuf mutators, sanitizer dictionaries, and differential invariants.
- **Chain (`chain_with`)**: `length-prefixed-binary-parsers` (ISS-095) -> `z3-angr-symbolic-concolic-execution` (ISS-088) -> `spatial-temporal-memory-mitigations` (ISS-092) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Deterministic In-Memory Harness Law: A fuzzing harness (`int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)`) must execute purely in-memory (`>= 5,000 execs/sec`), reset all global/static state between runs, never call `exit()`/`abort()` on expected parse errors, and free 100% of allocated memory before returning `0`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compile fuzz targets simultaneously with `-fsanitize=fuzzer,address,undefined` and bypass checksum/CRC gates during fuzzing (`#ifdef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`) so mutations reach deep state-machine paths.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Assert round-trip and differential invariants inside the harness: if `decode(data) -> ast` succeeds, verify `decode(encode(ast)) == ast` and compare optimized vs reference implementations.
2. Provide a protocol token dictionary (`-dict=tokens.dict`) and structure-aware mutator (`FuzzedDataProvider` / `libprotobuf-mutator` / `arbitrary::Arbitrary`) for complex structured inputs.
3. Run a separate MemorySanitizer (`-fsanitize=memory -fsanitize-memory-track-origins=2`) pass to catch uninitialized memory reads that ASan cannot see.
4. Minimize crash inputs (`-minimize_crash=1`) and permanently commit every minimized crash reproducer into the unit-test regression corpus.
5. Measure line and branch coverage (`llvm-cov`) to identify and unlock coverage plateaus.

## 5. Verification Gate
- `clang -std=c11 -O1 -g -fsanitize=address,undefined -Wall -Wextra -Werror`
