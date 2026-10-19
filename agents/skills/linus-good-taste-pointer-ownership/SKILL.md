---
name: linus-good-taste-pointer-ownership
id: ISS-191
token_budget: 800
chain_with: [c-systems-kernel, musk-five-step-deletion-engine, ten-point-zero-defect-precommit-gate]
description: "Linus Torvalds 'Good Taste' engineering: eliminating edge-case branches via data-structure redesign, indirect pointers, shallow nesting (`<= 3`), and ABI stability."
---
# `linus-good-taste-pointer-ownership` (ISS-191)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Linus Torvalds 'Good Taste' engineering: eliminating edge-case branches via data-structure redesign, indirect pointers, shallow nesting (`<= 3`), and ABI stability.
- **Chain (`chain_with`)**: `c-systems-kernel` (ISS-001) -> `musk-five-step-deletion-engine` (ISS-192) -> `ten-point-zero-defect-precommit-gate` (ISS-196) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Torvalds Good-Taste Law: 'Bad programmers worry about the code. Good programmers worry about data structures and their relationships.' Whenever a function contains special-case `if/else` branches for boundary conditions (empty list, head node vs interior node, first/last item), redesign the data structure or use indirect pointers (`node **pp = &head`) so the boundary case becomes the normal case and the `if` branch disappears completely.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Enforce the 3-Level Indentation Ceiling: if any function exceeds 3 levels of indentation, extract helper predicates or invert guard conditions into early returns (`if (!valid) return -EINVAL;`).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Never break existing external user/caller interfaces (`WE DO NOT BREAK USERSPACE`): add versioned flags or new entry points rather than silently changing established contract semantics.
2. Design clear, unambiguous ownership: every object has exactly ONE owner responsible for its lifecycle, or an explicit atomic reference count with documented acquisition/release rules.
3. Avoid deep OOP class hierarchies, factory-of-factory indirections, and speculative generic frameworks; write direct, concrete data transformations.
4. Name variables and functions after what they *are* and *do* concisely (`nr_pages`, `prev_tail`), keeping local scopes short.
5. Verify that refactoring to 'Good Taste' reduces cyclomatic complexity and branch count while preserving 100% test parity.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror`
