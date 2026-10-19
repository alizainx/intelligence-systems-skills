---
name: category-isomorphism-mental-models
id: ISS-189
token_budget: 800
chain_with: [feynman-first-principles-reduction, shannon-minimum-token-synthesis, polya-invariant-extremal-problem-solving]
description: "Cross-domain mathematical isomorphism & mental models: Category Theory (Functors/Monads), Information Theory (Shannon entropy/KL), Control/Thermodynamics/Queueing duality."
---
# `category-isomorphism-mental-models` (ISS-189)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Cross-domain mathematical isomorphism & mental models: Category Theory (Functors/Monads), Information Theory (Shannon entropy/KL), Control/Thermodynamics/Queueing duality.
- **Chain (`chain_with`)**: `feynman-first-principles-reduction` (ISS-181) -> `shannon-minimum-token-synthesis` (ISS-194) -> `polya-invariant-extremal-problem-solving` (ISS-186) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Structural-Isomorphism Transfer Law: Recognize when problems across different engineering fields share identical mathematical equations so proven theorems transfer directly: e.g., Electrical RC/RLC networks $\cong$ Mechanical Mass-Spring-Damper $\cong$ Thermal Resistance-Capacitance (`Lumped-Element Bond Graphs`); Kalman Filtering $\cong$ Gauss-Newton MAP Factor-Graph Optimization; SSA `phi` functions $\cong$ Pure Functional Continuation-Passing Style (`CPS`, Appel); and Database MVCC/Event-Sourcing $\cong$ Git DAG / Persistent Functional Data Structures.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Apply Universal Scaling & Bottleneck Laws across every domain: Amdahl's/USL Scalability Law, Little's Queueing Law ($L = \lambda W$), Kingman's Queue Delay Formula ($W_q \propto \frac{\rho}{1 - \rho}$), Shannon Channel Capacity ($C = B \log_2(1 + S/N)$), and Nyquist Sampling ($f_s > 2 B$).

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Verify algebraic laws when designing composable APIs: Semigroup/Monoid associativity + identity (`reduce`/`MapReduce` parallelizability requires associativity!), Functor composition (`map(f . g) == map(f) . map(g)`), and Monad associativity.
2. Beware of Kingman's Hockey-Stick Knee: any queueing system (CPU runqueue, thread pool, DB connection pool, disk IOPS, CAN bus) driven above $\rho = \lambda / \mu > 80\%$ utilization experiences nonlinear $1/(1-\rho)$ tail-latency explosion under burst variance.
3. Distinguish Ergodic (ensemble average == time average) from Non-Ergodic systems (where a single absorbing ruin state $x = 0$ makes time-average growth rate differ from expected value — Kelly Criterion).
4. Use Galois Connections / Abstract Interpretation to map concrete program states safely to decidable abstract lattices.
5. Verify that all preconditions of the source isomorphism hold in the target domain before transferring a theorem.

## 5. Verification Gate
- `python3 -c 'import math; ...'`
