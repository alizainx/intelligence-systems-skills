# AGENTS.md — Intelligence Systems Skills v2.0 (`200` Top-1% Skills Overlay)

> **Repository**: `https://github.com/alizainx/intelligence-systems-skills`  
> **Location**: `agents/` (copy or mount it wherever your agent runtime loads skills from)  
> **Skill Inventory**: **200 Pure `SKILL.md` Skills** (`ISS-001` .. `ISS-200`), flat under `agents/skills/`  
> **Zero Clutter Guarantee**: Every skill folder contains **ONLY `SKILL.md`** (`0` `.py` test scripts, `0` `.toml` files, `0` bloat).

## 1. Core Engineering Philosophy (1000+ Years Distilled Rigor)

1. **Linus Torvalds ("Good Taste" & Data Structures First)**: Design data structures, memory layouts, and pointer ownership (`node **pp = &head`) first so special-case `if/else` branches disappear. Enforce `<= 3` indentation levels and never break userspace/caller ABI contracts.
2. **Elon Musk (First-Principles 5-Step Deletion Engine)**: (1) Make requirements less dumb, (2) Delete unnecessary parts/abstractions/dependencies, (3) Simplify & optimize only what survives deletion, (4) Accelerate compile/test cycle time (`< 1s`), (5) Automate last.
3. **Founders of CS & AI (Turing, Dijkstra, Knuth, Ritchie, Shannon, McCarthy, Hinton)**: Enforce loop variants/invariants, cache-line mechanical sympathy, exact numerical conditioning ($\kappa(A)$), zero train/val/test leakage, and maximum Shannon information per token.
4. **Skill-to-Skill Chaining (`chain_with` O(1) Graph Routing)**: Every `SKILL.md` embeds explicit `chain_with` links to its exact companion skills (`Upstream -> Active -> Downstream`). Agents traverse `agents/skill-graph.json` or the `chain_with` header in `O(1)` hops, loading at most `1–3` skills (`~600` tokens/skill, `<= 2,400` total tokens) per task.
5. **Web-Agent & Coding-Agent Fastpath**: Web agents distill raw HTML into pruned Accessibility Trees (`AXTree`, `< 1,500` tokens, `90%+` token savings), batch multi-field actions into single-turn macro-actions, synchronize via deterministic DOM/network predicates (`0` fixed `sleep()`), and halt for user confirmation before irreversible transactions.

## 2. Skill Index (`agents/skills/<name>/SKILL.md`)

One flat folder, one `SKILL.md` per skill. Regenerated from the files by `tests/agents/build_index.py`.

<!-- SKILLS:BEGIN -->
<!-- SKILLS:END -->

## 3. Execution & Verification Protocol (`UNDERSTAND -> CHAIN -> IMPLEMENT -> VERIFY`)

1. **Discover (`Tier 0`)**: Match task intent in `agents/registry.json` (`ISS-001`..`ISS-200`).
2. **Chain (`Tier 1`)**: Load primary `SKILL.md` + up to `2` `chain_with` companion `SKILL.md` files (`<= 2,400` tokens total).
3. **Verify (`10-Point Zero-Defect Gate`)**: Audit null/bounds/overflow (`nmemb <= SIZE_MAX / size`), deterministic cleanup (`RAII`/`defer`/`goto err`), concurrency race-freedom, zero injection, constant-time crypto, and execute actual compiler/test verification before reporting `VERIFIED`.
