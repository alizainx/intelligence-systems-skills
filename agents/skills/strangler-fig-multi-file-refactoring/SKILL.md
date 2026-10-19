---
name: strangler-fig-multi-file-refactoring
id: ISS-197
token_budget: 800
chain_with: [callgraph-slice-codebase-archaeology, hermetic-bazel-nix-ci-pipelines, ten-point-zero-defect-precommit-gate]
description: "Large-scale multi-file refactoring: Characterization (Golden Master) pinning tests, Strangler Fig seam extraction, Expand-Contract ABI evolution, and atomic commits."
---
# `strangler-fig-multi-file-refactoring` (ISS-197)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Large-scale multi-file refactoring: Characterization (Golden Master) pinning tests, Strangler Fig seam extraction, Expand-Contract ABI evolution, and atomic commits.
- **Chain (`chain_with`)**: `callgraph-slice-codebase-archaeology` (ISS-183) -> `hermetic-bazel-nix-ci-pipelines` (ISS-198) -> `ten-point-zero-defect-precommit-gate` (ISS-196) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Feathers Characterization-First & Expand-Contract Law: Never refactor untested legacy code and never mix behavioral changes with structural refactoring in the same step; first lock down existing behavior (including subtle edge quirks) with a deterministic Characterization Test Suite, then evolve interfaces via `Expand (add new API alongside old) -> Migrate Callers Incrementally -> Verify Parity -> Contract (delete old API)`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Maintain a 100% compiling, test-passing workspace after every single intermediate file edit.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Update modules in strict topological dependency order: update leaf types/interfaces FIRST, then middle services, and top-level callers/Adapters LAST.
2. Use Branch-by-Abstraction or dual-execution shadow comparison (`assert new_impl(x) == legacy_impl(x)`) before cutting over critical production paths.
3. Verify that all call sites, re-exports, serialization schemas, and mock/test fixtures are updated atomically when renaming or changing signatures (`grep`/`lsp references` count == 0 stale refs).
4. Keep cyclic module dependencies at zero (`DAG` module graph enforced by import linters).
5. Run the full characterization + regression test suite after removing the legacy code path.

## 5. Verification Gate
- `python3 -m pytest -q`
