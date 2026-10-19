#!/usr/bin/env python3
"""Regenerate agents/registry.json, agents/skill-graph.json and the skill table in
agents/AGENTS.md from the SKILL.md files under skills/. Nothing is hardcoded:
every count, token estimate and hash is computed from the files on disk."""

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / "agents"
SKILLS = ROOT / "skills"
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = FM.match(text)
    if not m:
        raise ValueError(f"{path}: missing frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
        else:
            v = v.strip('"')
        meta[k.strip()] = v
    return meta, text


def tokens(text):
    return -(-len(text) // 4)  # ceil(chars / 4), a conservative estimate; no tokenizer dependency


def main():
    skills = []
    for p in sorted(SKILLS.glob("*/SKILL.md")):  # flat skills only; category skills use schemas/skill-registry.json
        meta, text = parse(p)
        skills.append({
            "id": meta["id"],
            "name": meta["name"],
            "path": p.relative_to(ROOT).as_posix(),
            "tokens": tokens(text),
            "sha256_prefix": hashlib.sha256(text.encode()).hexdigest()[:16],
            "chain_with": meta.get("chain_with", []),
            "description": meta["description"],
        })
    skills.sort(key=lambda s: s["id"])
    by_name = {s["name"]: s for s in skills}

    registry = {
        "schema_version": "2.0.0",
        "repository": "https://github.com/alizainx/intelligence-systems-skills",
        "total_skills": len(skills),
        "mean_tokens_per_skill": round(sum(s["tokens"] for s in skills) / len(skills), 1),
        "max_chained_skills_per_turn": 3,
        "skills": skills,
    }
    (AGENTS / "registry.json").write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")

    nodes = {}
    for s in skills:
        nodes[s["name"]] = {
            "id": s["id"],
            "path": s["path"],
            "chain_with": [
                {"name": c, "id": by_name[c]["id"], "path": by_name[c]["path"]}
                for c in s["chain_with"] if c in by_name
            ],
        }
    graph = {
        "schema_version": "2.0.0",
        "description": "O(1) skill-to-skill chaining and routing graph",
        "total_nodes": len(nodes),
        "nodes": nodes,
    }
    (AGENTS / "skill-graph.json").write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")

    rows = ["| ID | Skill | Trigger |", "| :--- | :--- | :--- |"]
    rows += [f"| `{s['id']}` | `{s['name']}` | {s['description']} |" for s in skills]
    md = AGENTS / "AGENTS.md"
    text = md.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- SKILLS:BEGIN -->\n).*?(\n<!-- SKILLS:END -->)",
                 lambda m: m.group(1) + "\n".join(rows) + m.group(2), text, flags=re.S)
    if new == text and "<!-- SKILLS:BEGIN -->" not in text:
        sys.exit("AGENTS.md has no SKILLS markers")
    md.write_text(new, encoding="utf-8")
    print(f"indexed {len(skills)} skills")


if __name__ == "__main__":
    main()
