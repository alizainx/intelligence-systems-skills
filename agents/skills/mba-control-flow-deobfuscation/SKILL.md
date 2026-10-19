---
name: mba-control-flow-deobfuscation
id: ISS-087
token_budget: 800
chain_with: [z3-angr-symbolic-concolic-execution, ssa-lifting-type-reconstruction, dataflow-alias-loop-optimizations]
description: "Deobfuscation of Mixed Boolean-Arithmetic (MBA) expressions, opaque predicates, control-flow flattening (CFF), and custom bytecode VM virtualization."
---
# `mba-control-flow-deobfuscation` (ISS-087)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Deobfuscation of Mixed Boolean-Arithmetic (MBA) expressions, opaque predicates, control-flow flattening (CFF), and custom bytecode VM virtualization.
- **Chain (`chain_with`)**: `z3-angr-symbolic-concolic-execution` (ISS-088) -> `ssa-lifting-type-reconstruction` (ISS-083) -> `dataflow-alias-loop-optimizations` (ISS-075) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Linear MBA Bitwise Identity Law: Any linear Mixed Boolean-Arithmetic expression $\sum c_i e_i(x, y)$ over $n$-bit bitvectors is uniquely determined by its $2^k$ truth-table outputs on $\{0, 1\}^k$ and simplifies algebraically via basis decomposition (e.g., $x + y = (x \oplus y) + 2(x \land y) = (x \lor y) + (x \land y)$) verified by SMT (`Z3`).

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Unflatten Control-Flow Flattening (`switch (state_var)` dispatcher loops) by symbolically executing each basic block from its entry `state_var == K_i` to its exit assignment `state_var = K_j` and rewiring direct CFG edges $B_i \to B_j$.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Detect and prune Opaque Predicates (branches where `Z3` proves `cond == True` or `cond == False` for all 64-bit inputs, such as $7y^2 - 1 \neq x^2$ or $(x(x+1)) \bmod 2 == 0$).
2. After simplifying MBA expressions and pruning dead opaque branches, run constant propagation and dead-code elimination (`DCE`) to collapse junk instruction chains.
3. When reversing VM-obfuscated binaries (`VMProtect`/`Themida`-style bytecode), locate the Dispatcher loop (`VIP` fetch -> handler table lookup), lift each VM handler to SSA IR, and emit simplified virtual instructions.
4. Never apply an algebraic rewrite rule without checking bitvector equivalence across all bit widths (`BitVec(64)`) in Z3.
5. Verify deobfuscated functions against the original obfuscated binary across randomized boundary test vectors.

## 5. Verification Gate
- `python3 -c 'from sympy import *; ...'`
