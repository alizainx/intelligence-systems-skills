---
name: common-lisp-clos-macros
id: ISS-036
token_budget: 800
chain_with: [scheme-continuations-hygiene, racket-language-oriented, clojure-persistent-stm]
description: "ANSI Common Lisp (SBCL) type declarations (`(declare (type fixnum ...))`), hygienic `gensym` macros, CLOS generic dispatch, and restart conditions."
---
# `common-lisp-clos-macros` (ISS-036)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: ANSI Common Lisp (SBCL) type declarations (`(declare (type fixnum ...))`), hygienic `gensym` macros, CLOS generic dispatch, and restart conditions.
- **Chain (`chain_with`)**: `scheme-continuations-hygiene` (ISS-037) -> `racket-language-oriented` (ISS-038) -> `clojure-persistent-stm` (ISS-039) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- McCarthy/Steele Symbolic-Compilation Law: Evaluate macro arguments once into `gensym` bindings (`with-gensyms`) and add explicit SBCL type/optimize declarations in numeric kernels to eliminate boxing.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Separate error signaling (`error`/`signal`) from recovery policy using Common Lisp's Condition System (`restart-case` + `handler-bind`) so low-level frames can recover without unwinding the stack.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Prevent variable capture and multiple evaluation in `defmacro` by binding inputs to `gensym` symbols.
2. Avoid mutating literal constants (`'(1 2 3)` or `"literal"`); construct fresh heap lists via `(list ...)` or `(copy-list ...)`.
3. Specialize arrays (`(make-array n :element-type '(unsigned-byte 64))`) and declare `(optimize (speed 3) (safety 1))` so SBCL emits unboxed SIMD assembly.
4. Name dynamic special variables with earmuffs (`*config*`) and constants with `+limit+`.
5. Inspect SBCL compiler notes (`sb-ext:compiler-note`) to eliminate all type-uncertainty and float-boxing warnings.

## 5. Verification Gate
- `sbcl --noinform --non-interactive --eval '(compile-file "module.lisp")'`
