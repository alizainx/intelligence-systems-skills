---
name: lexer-pratt-lr-glr-parsers
id: ISS-071
token_budget: 800
chain_with: [hindley-milner-bidirectional-types, ssa-construction-dominance-frontier, zero-injection-context-parsers]
description: "Zero-copy DFA lexers, Pratt TDOP expression parsers, LR(1)/LALR/GLR grammar engines, error-recovery synchronization, and lossless CST/ASTs."
---
# `lexer-pratt-lr-glr-parsers` (ISS-071)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Zero-copy DFA lexers, Pratt TDOP expression parsers, LR(1)/LALR/GLR grammar engines, error-recovery synchronization, and lossless CST/ASTs.
- **Chain (`chain_with`)**: `hindley-milner-bidirectional-types` (ISS-072) -> `ssa-construction-dominance-frontier` (ISS-074) -> `zero-injection-context-parsers` (ISS-093) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Pratt Binding-Power Law: Parse binary and unary operators via a single table-driven Top-Down Operator Precedence loop (`parse_expr(min_bp)`) where left-associative ops have `(lbp, rbp) = (p, p+1)` and right-associative ops have `(lbp, rbp) = (p, p)`.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Represent tokens and AST spans as 32-bit byte offsets (`struct Span { uint32_t lo, hi; }`) into an immutable memory-mapped source buffer (`0` string allocations during lexing) and allocate AST nodes from a contiguous flat array arena.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Synchronize parser errors at statement/block boundaries (`;`, `}`, `fn`, `let`) and emit an `Expr::Error(Span)` poison node so a single pass reports multiple diagnostics without cascading false errors.
2. Bound maximum parser recursion depth (`depth <= 1024`) to prevent stack overflow on adversarial deeply-nested inputs (`((((...))))`).
3. Intern all identifier strings into a single Symbol Interner (`SymId(u32)`) so downstream name resolution and typechecking perform `O(1)` integer comparisons.
4. Validate UTF-8 multi-byte codepoints cleanly without splitting codepoints across error diagnostic spans.
5. Test parser round-trip fidelity (`format(parse(src)) == src`) and fuzz against malformed inputs.

## 5. Verification Gate
- `gcc -std=c11 -O2 -Wall -Wextra -Werror -fsanitize=address,undefined`
