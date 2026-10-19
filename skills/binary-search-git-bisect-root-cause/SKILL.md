---
name: binary-search-git-bisect-root-cause
id: ISS-187
token_budget: 700
chain_with: [callgraph-slice-codebase-archaeology, frida-pin-dynamic-instrumentation, ten-point-zero-defect-precommit-gate]
description: "Scientific root-cause debugging: Wolf Fence binary search (`git bisect`), minimal deterministic reproducers, delta debugging, and five-whys fix verification."
---
# `binary-search-git-bisect-root-cause` (ISS-187)

## 1. First-Principles Invariant
- Agans / Zeller Scientific-Debugging Law: Never apply a speculative 'shotgun' code tweak hoping a bug disappears; (1) Reproduce the failure deterministically in a minimal automated test (`< 1s` runtime), (2) Bisect the state space or commit history (`git bisect run`) in $O(\log_2 N)$ steps to isolate the exact first divergence between expected invariant and actual state, and (3) Prove the root cause by demonstrating that the minimal test FAILS before the fix and PASSES after the fix.

## 2. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Distinguish the crash site (symptom where a corrupted pointer or `NaN` is finally read) from the origination site (where the invariant was first violated) by placing assertions or hardware watchpoints at producer boundaries.

## 3. Zero-Bug & Zero-Vulnerability Guards
1. Change at most ONE variable per diagnostic experiment and restore any unsuccessful diagnostic probe immediately.
2. For intermittent concurrency/timing bugs (`Heisenbugs`), record execution deterministically (`rr record` / `TSan` / fixed RNG seeds) or stress the suspected race window with targeted thread yields.
3. Shrink large failing input files automatically using syntax/line Delta Debugging (`ddmin`) until removing any single line makes the bug disappear.
4. Once the root cause is confirmed, sweep the entire codebase for sibling occurrences of the same anti-pattern (`Variant Analysis`).
5. Never delete or weaken an existing unit test to make a build green.

## 4. Verification Gate
- `python3 -m pytest -q`
