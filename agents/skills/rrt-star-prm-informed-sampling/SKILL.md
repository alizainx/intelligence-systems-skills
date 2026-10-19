---
name: rrt-star-prm-informed-sampling
id: ISS-147
token_budget: 800
chain_with: [astar-hybrid-astar-lattice-search, se3-so3-lie-algebra-kinematics, scp-ipopt-trajectory-optimization]
description: "Sampling-based motion planning in high-DOF configuration spaces: Bi-RRT, RRT*, Informed RRT* prolate hyperellipsoid sampling, BIT*, PRM, and shortcutting."
---
# `rrt-star-prm-informed-sampling` (ISS-147)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Sampling-based motion planning in high-DOF configuration spaces: Bi-RRT, RRT*, Informed RRT* prolate hyperellipsoid sampling, BIT*, PRM, and shortcutting.
- **Chain (`chain_with`)**: `astar-hybrid-astar-lattice-search` (ISS-146) -> `se3-so3-lie-algebra-kinematics` (ISS-141) -> `scp-ipopt-trajectory-optimization` (ISS-150) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Karaman-Frazzoli Asymptotic-Optimality & Informed-Ellipsoid Law: Rewire neighbors within radius $r_n = \min\left(\gamma_{\text{RRT}^*}\left(\frac{\log n}{n}\right)^{1/d},\; \eta\right)$ (`RRT*`), and once an initial solution of cost $c_{\text{best}}$ is found, sample directly inside the prolate hyperellipsoid $\{x \in \mathcal{X} : \|x - x_{\text{start}}\|_2 + \|x_{\text{goal}} - x\|_2 \le c_{\text{best}}\}$ (`Informed RRT*`) so convergence in high dimensions $d \ge 6$ accelerates by orders of magnitude.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Validate edge collision (`collisionFree(q_a, q_b)`) using recursive bisection (van der Corput sequence) at resolution $\Delta q \le r_{\text{min\_clearance}} / L_{\text{arm}}$ rather than coarse endpoints.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Always verify that both $q_{\text{start}}$ and $q_{\text{goal}}$ satisfy joint limits and are collision-free (including self-collision) BEFORE starting tree expansion.
2. Use Bidirectional RRT-Connect (`Bi-RRT`) with alternating tree swaps for rapid initial feasibility in narrow passages, followed by post-processing B-spline shortcutting with continuous collision checks.
3. Maintain parent-to-child adjacency lists so when an `RRT*` rewiring operation lowers the cost $g(v)$ of an internal node $v$, the cost reduction $\Delta g$ propagates recursively to all descendants in $v$'s subtree.
4. Weight configuration-space distance metrics by link lengths ($\|q_1 - q_2\|_W = \sqrt{(q_1 - q_2)^T W (q_1 - q_2)}$) so base joints carry higher metric weight than wrist joints.
5. Enforce a hard wall-clock planning deadline (`e.g., 50ms`) returning the best verified path or a clean failure code.

## 5. Verification Gate
- `python3 -c 'import numpy as np; ...'`
