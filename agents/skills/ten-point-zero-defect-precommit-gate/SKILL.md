---
name: ten-point-zero-defect-precommit-gate
id: ISS-196
token_budget: 800
chain_with: [spatial-temporal-memory-mitigations, zero-injection-context-parsers, honest-evidence-verification-gate]
description: "Mandatory 10-Point Zero-Bug & Zero-Vulnerability Pre-Commit Audit across memory, arithmetic, concurrency, injection, crypto, timeouts, and boundary cases."
---
# `ten-point-zero-defect-precommit-gate` (ISS-196)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Mandatory 10-Point Zero-Bug & Zero-Vulnerability Pre-Commit Audit across memory, arithmetic, concurrency, injection, crypto, timeouts, and boundary cases.
- **Chain (`chain_with`)**: `spatial-temporal-memory-mitigations` (ISS-092) -> `zero-injection-context-parsers` (ISS-093) -> `honest-evidence-verification-gate` (ISS-200) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Zero-Defect Constructive Gate Law: No code, script, query, or configuration may be emitted or committed until all 10 orthogonal defect classes have been audited and eliminated in the draft itself:

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Run the 10-Point Audit Checklist mentally before writing the file and programmatically via compilers/sanitizers/tests immediately after writing:

## 4. Zero-Bug & Zero-Vulnerability Guards
1. (1) **Null/Option Safety** & (2) **Spatial Bounds** (`0 <= idx < len`, `len <= cap - offset`) & (3) **Arithmetic Overflow/NaN** (`nmemb <= SIZE_MAX / size`, `denom != 0`, `isfinite(x)`).
2. (4) **Deterministic Resource Cleanup** (`RAII`/`defer`/`with`/`goto err` on EVERY error path) & (5) **Concurrency Safety** (strict lock hierarchy, zero data races, no lock held across `await`/blocking I/O).
3. (6) **Zero Injection** (100% parameterized SQL, `shell=False` argv arrays, canonical `realpath` confinement, escaped DOM/HTML) & (7) **Crypto Hygiene** (CSPRNG, AEAD, `compare_digest`, zero hardcoded secrets).
4. (8) **Bounded Timeouts & Backpressure** (explicit connect/read/write deadlines and bounded queues on all external I/O) & (9) **Boundary Inputs** (tested on `0`, `1`, empty, max-limit, duplicate, and malformed inputs).
5. (10) **Compiler & Test Execution** (`-Wall -Wextra -Werror` / strict typecheck + automated unit/adversarial test suite exiting `0`).

## 5. Verification Gate
- `python3 -m pytest -q`
