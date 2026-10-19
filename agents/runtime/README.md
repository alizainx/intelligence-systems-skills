# `agents/runtime`

Agents read `registry.json` (Tier 0), follow `skill-graph.json` (O(1) chaining), and load at most 3 `SKILL.md` files (`<= 2,400` tokens total) per task. Copy or mount `agents/` wherever your runtime loads skills from.
