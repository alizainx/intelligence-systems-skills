---
name: scheme-continuations-hygiene
id: ISS-037
token_budget: 800
chain_with: [racket-language-oriented, common-lisp-clos-macros, lexer-pratt-lr-glr-parsers]
description: "R6RS/R7RS Scheme proper tail recursion, hygienic `syntax-rules`/`syntax-case` macros, `dynamic-wind` resource safety, and numeric tower."
---
# `scheme-continuations-hygiene` (ISS-037)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: R6RS/R7RS Scheme proper tail recursion, hygienic `syntax-rules`/`syntax-case` macros, `dynamic-wind` resource safety, and numeric tower.
- **Chain (`chain_with`)**: `racket-language-oriented` (ISS-038) -> `common-lisp-clos-macros` (ISS-036) -> `lexer-pratt-lr-glr-parsers` (ISS-071) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Sussman/Steele Lambda-Ultimate Law: Express all iterative loops as tail-recursive calls (`named let`) guaranteed by the Scheme standard to consume `O(1)` stack frames.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Protect resource lifetimes across first-class continuation (`call/cc`) jumps using `dynamic-wind` (`before`, `thunk`, `after` thunks) or delimited continuations.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Use `syntax-rules` or `syntax-case` hygienic transformers instead of unhygienic `define-macro`.
2. Preserve exact rational arithmetic (`1/3`, `exact->inexact`) until floating-point hardware evaluation is explicitly required.
3. Use `letrec*` for mutually recursive lexical bindings without reading uninitialized slots.
4. Enforce immutable pairs (`srfi-116`) or explicit functional updates over `set-car!`/`set-cdr!` mutation.
5. Parameterize dynamic context via `make-parameter` and `parameterize` rather than global `set!`.

## 5. Verification Gate
- `guile --auto-compile -s test.scm`
