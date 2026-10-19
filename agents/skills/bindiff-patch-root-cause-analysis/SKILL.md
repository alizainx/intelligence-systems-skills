---
name: bindiff-patch-root-cause-analysis
id: ISS-089
token_budget: 800
chain_with: [elf-pe-macho-binary-triage, ssa-lifting-type-reconstruction, spatial-temporal-memory-mitigations]
description: "Binary diffing (BinDiff/Diaphora graph isomorphism), security patch analysis (1-day root-cause extraction), and regression invariant verification."
---
# `bindiff-patch-root-cause-analysis` (ISS-089)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Binary diffing (BinDiff/Diaphora graph isomorphism), security patch analysis (1-day root-cause extraction), and regression invariant verification.
- **Chain (`chain_with`)**: `elf-pe-macho-binary-triage` (ISS-081) -> `ssa-lifting-type-reconstruction` (ISS-083) -> `spatial-temporal-memory-mitigations` (ISS-092) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- CFG Graph-Isomorphism & Patch-Delta Law: Match functions between unpatched ($B_0$) and patched ($B_1$) binaries using a hierarchy of invariants: (1) exact callgraph + CFG topological hashes (`MD-Index`), (2) string/constant references, and (3) small-prime product signatures of basic-block instruction mnemonics.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Isolate security fixes by ranking modified functions with minimal basic-block delta (`1-5` added blocks containing new bounds comparisons `cmp`/`ja`, `SIZE_MAX` overflow checks, or pointer nullifying writes after `free`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. For every modified basic block in a security patch, extract the exact newly added predicate $P_{\text{new}}$ and compute $B_0 \land \neg P_{\text{new}}$ to characterize the vulnerable input space.
2. Verify whether the patch is complete by checking all sibling callers, analogous protocol opcodes, and integer signedness conversions for variant vulnerabilities.
3. Audit whether newly added error paths inside the patch release all previously acquired locks and heap allocations (`goto err_free` leak check).
4. Document the root cause using CWE classification, exact before/after assembly/IR diff, and trigger condition.
5. Write a deterministic regression test verifying that the vulnerable input fails safely without memory corruption.

## 5. Verification Gate
- `diff -u <(objdump -d v1.o) <(objdump -d v2.o)`
