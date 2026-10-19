---
name: hermetic-bazel-nix-ci-pipelines
id: ISS-198
token_budget: 800
chain_with: [slsa-sbom-reproducible-supply-chain, translation-validation-self-hosting, linux-from-scratch-bootstrap]
description: "Hermetic, content-addressable build systems (Bazel/Buck2/Nix/CMake-Ninja), fine-grained DAG caching, sanitizer matrix gates, and zero-flake test isolation."
---
# `hermetic-bazel-nix-ci-pipelines` (ISS-198)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Hermetic, content-addressable build systems (Bazel/Buck2/Nix/CMake-Ninja), fine-grained DAG caching, sanitizer matrix gates, and zero-flake test isolation.
- **Chain (`chain_with`)**: `slsa-sbom-reproducible-supply-chain` (ISS-099) -> `translation-validation-self-hosting` (ISS-080) -> `linux-from-scratch-bootstrap` (ISS-061) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Hermetic Pure-Function Build Law: Every build and test action must be a pure deterministic function $O = f(\text{declared\_inputs}, \text{pinned\_toolchain}, \text{fixed\_env})$ with zero undeclared host filesystem reads, zero network access during build/test, and content-addressed SHA-256 action caching.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Isolate every test execution inside a private temporary directory (`$TEST_TMPDIR`), ephemeral loopback port (`bind(:0)`), and deterministic simulated clock/seed so tests have `0.0%` flakiness under high parallel load (`-j $(nproc)`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Forbid globbing undeclared system paths or relying on ambient `$PATH` / `$LD_LIBRARY_PATH` environment variables inside build rules.
2. Separate fast unit tests (`< 100ms`, zero I/O, run on every save) from integration/e2e suites, and fail any test that exceeds its declared timeout tier.
3. Run continuous Sanitizer CI matrices: (1) Release `-O2 -Werror`, (2) `ASan + LSan + UBSan`, (3) `TSan` (for concurrent code), and (4) Static Analysis (`-fanalyzer` / `clippy` / `mypy --strict`).
4. Eliminate `sleep()`-based synchronization in tests completely; synchronize on explicit channels, condition variables, or deterministic mock clocks.
5. Verify zero test flakiness by running new tests `100` times in parallel (`--repeat=100 -j 8`).

## 5. Verification Gate
- `ninja -v && ctest --output-on-failure`
