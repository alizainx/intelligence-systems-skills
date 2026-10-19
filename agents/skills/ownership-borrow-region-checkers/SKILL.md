---
name: ownership-borrow-region-checkers
id: ISS-073
token_budget: 800
chain_with: [rust-ownership-nostd, hindley-milner-bidirectional-types, ssa-construction-dominance-frontier]
description: "Affine/linear move semantics, Non-Lexical Lifetimes (NLL) CFG region inference, aliasability XOR mutability (`&T` vs `&mut T`), and effect systems."
---
# `ownership-borrow-region-checkers` (ISS-073)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Affine/linear move semantics, Non-Lexical Lifetimes (NLL) CFG region inference, aliasability XOR mutability (`&T` vs `&mut T`), and effect systems.
- **Chain (`chain_with`)**: `rust-ownership-nostd` (ISS-003) -> `hindley-milner-bidirectional-types` (ISS-072) -> `ssa-construction-dominance-frontier` (ISS-074) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Aliasing XOR Mutability Law: At every program point $p$ in the Control Flow Graph, a memory path (place $\pi$) may have either $N \ge 1$ shared read-only loans (`&\pi`) OR exactly $1$ exclusive mutable loan (`&mut \pi`) with zero active aliases.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Compute liveness of region variables over the MIR/CFG points (`outlives` constraints `'a: 'b` at point $p$) using Polonius/NLL dataflow fixpoint iteration rather than coarse lexical block scopes.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Track partial moves and field-level initialization states on product types (`struct` paths `x.a` vs `x.b`) across every CFG branch and merge point.
2. Ensure every active loan of place $\pi$ is killed or out of live range before $\pi$ is mutated, moved, or dropped (`StorageDead(\pi)`).
3. Prevent escaping stack references by verifying that return regions outlive the function body's local frame region (`'static` or caller-bound `'a`).
4. Insert deterministic drop glue (`drop_in_place`) along both normal control flow and unwind edges ONLY for initialized fields.
5. Verify borrow-checker soundness against move-while-borrowed, use-after-move, and loop-reborrow test cases.

## 5. Verification Gate
- `cargo test --all-targets || gcc -std=c11 -O2 -Wall -Wextra -Werror`
