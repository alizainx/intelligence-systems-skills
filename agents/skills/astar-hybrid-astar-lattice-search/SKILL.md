---
name: astar-hybrid-astar-lattice-search
id: ISS-146
token_budget: 800
chain_with: [rrt-star-prm-informed-sampling, frenet-corridor-dynamic-avoidance, semantic-occupancy-grid-mapping]
description: "Grid & State-Lattice graph search: A*, Weighted/Anytime A*, Lifelike D* Lite incremental replanning, Theta*, and Kinematic Hybrid A* (Reeds-Shepp/Dubins)."
---
# `astar-hybrid-astar-lattice-search` (ISS-146)

## 1. Skill-Chain Routing (`O(1)` Hop)
- **Trigger**: Grid & State-Lattice graph search: A*, Weighted/Anytime A*, Lifelike D* Lite incremental replanning, Theta*, and Kinematic Hybrid A* (Reeds-Shepp/Dubins).
- **Chain (`chain_with`)**: `rrt-star-prm-informed-sampling` (ISS-147) -> `frenet-corridor-dynamic-avoidance` (ISS-148) -> `semantic-occupancy-grid-mapping` (ISS-139) (load via `agents/skill-graph.json`; max 3 skills/turn).

## 2. First-Principles Invariant
- Admissible-Heuristic & Non-Holonomic Feasibility Law: Use an admissible, consistent heuristic $h(n) \le c^*(n, g)$ (Octile distance for 8-connected grids; $\max(\text{Dubins/Reeds-Shepp length}(x, g),\; \text{2D Holonomic-with-Obstacles distance}(x, g))$ for Hybrid A*) so expansions are optimal and respect minimum turning radius $R_{\min} = L / \tan(\delta_{\max})$.

## 3. Fast-Pass Low-Token Protocol (Web & Coding Agents)
- Represent the closed/visited table as a flat direct-indexed array (`visited[idx] == search_epoch_id`) and open set as a binary/radix heap for zero-allocation `O(1)` reset between planning cycles.

## 4. Zero-Bug & Zero-Vulnerability Guards
1. Prevent diagonal corner-cutting through checker-pattern obstacles in 8-connected grid A*: moving diagonally $(dx, dy) = (\pm 1, \pm 1)$ is legal ONLY if both cardinal neighbors $(x+dx, y)$ and $(x, y+dy)$ are also collision-free.
2. Check continuous footprint collision along motion primitives (disk-covering or oriented bounding box swept volume) — never check only the center cell.
3. In Hybrid A*, penalize reverse gear transitions and gear-switching cusps in the edge cost $g(n)$ so paths remain smooth and drivable.
4. Anchor analytic Reeds-Shepp / Dubins shot expansions periodically when within close range of the goal to achieve exact continuous goal pose $(x_g, y_g, \theta_g)$.
5. Verify that every returned path starts at $x_{\text{start}}$, ends within tolerance of $x_{\text{goal}}$, satisfies $\kappa(s) \le \kappa_{\max}$, and has zero obstacle intersections.

## 5. Verification Gate
- `python3 -c 'import heapq, math; ...'`
