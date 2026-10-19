---
name: python-deterministic-typing
id: ISS-021
token_budget: 800
chain_with: [zero-leakage-feature-pipelines, svd-qr-cholesky-conditioned-linalg, typescript-sound-types]
description: "Python 3.11+ strict PEP 484/695 typing, frozen slotted dataclasses, vectorized NumPy/PyTorch tensor ops, and async TaskGroup safety."
---
# `python-deterministic-typing` (ISS-021)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Python 3.11+ strict PEP 484/695 typing, frozen slotted dataclasses, vectorized NumPy/PyTorch tensor ops, and async TaskGroup safety.
- **Chain (`chain_with`)**: `zero-leakage-feature-pipelines` (ISS-101) -> `svd-qr-cholesky-conditioned-linalg` (ISS-171) -> `typescript-sound-types` (ISS-023) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Van Rossum Explicit-Boundary Law: Type-annotate 100% of function signatures, freeze domain state (`@dataclass(frozen=True, slots=True)`), and vectorize array math in C/SIMD (`numpy`/`scipy`) rather than Python `for` loops.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Validate external JSON/env/CLI payloads at ingress and manage all files, locks, and sockets via `with` / `async with` context managers (`asyncio.TaskGroup`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never use mutable default arguments (`def fn(items: list[int] = []):`); use `None` or `field(default_factory=list)`.
2. Ban `eval()`, `exec()`, `pickle.loads()`, `yaml.load()` (without `SafeLoader`), and `subprocess.run(..., shell=True)`.
3. Catch specific exception classes (`ValueError`, `OSError`) and chain causes via `raise DomainError(...) from err`.
4. Hold strong references to background `asyncio.Task` objects and bound concurrency with `asyncio.Semaphore(N)`.
5. Pin deterministic seeds (`random`, `numpy.random.default_rng(seed)`) in all stochastic algorithms.

## 5. Verification Gate
- `python3 -m py_compile && mypy --strict && pytest -q`
