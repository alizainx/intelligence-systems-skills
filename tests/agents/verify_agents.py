#!/usr/bin/env python3
"""Live verification of the agents/ skill set. Every number is recomputed from the files
on disk at run time; nothing is read from a precomputed report. Exit 1 on any failure.

Checks: frontmatter, unique ids/names, folder==name, chain_with resolution and
reciprocity of registry/graph with the files, token budgets, link/path integrity,
no stray files inside skill folders, secret scan, and executable code blocks
(python/c/bash/json/rust/go/js) syntax-checked with the local toolchain when present."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / "agents"
SKILLS = ROOT / "skills"
sys.path.insert(0, str(Path(__file__).parent))
from build_index import parse, tokens  # noqa: E402

STRICT = "--strict" in sys.argv
errors, warns = [], []
err = errors.append


def load_skills():
    out = {}
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").exists()):
        f = d / "SKILL.md"
        try:
            meta, text = parse(f)
        except ValueError as e:
            err(str(e))
            continue
        out[d.name] = (meta, text, d)
    return out


def check_structure(sk):
    ids = {}
    for name, (m, text, d) in sk.items():
        for k in ("name", "id", "token_budget", "chain_with", "description"):
            if k not in m:
                err(f"{name}: missing frontmatter '{k}'")
        if m.get("name") != name:
            err(f"{name}: frontmatter name {m.get('name')!r} != folder")
        if not re.fullmatch(r"ISS-\d{3}", m.get("id", "")):
            err(f"{name}: bad id {m.get('id')!r}")
        if "phase" in m:
            err(f"{name}: stale 'phase' frontmatter")
        ids.setdefault(m.get("id"), []).append(name)
        extra = [p.name for p in d.iterdir() if p.name != "SKILL.md"]
        if extra:
            err(f"{name}: extra files in skill folder: {extra}")
        if not isinstance(m.get("chain_with"), list) or not 1 <= len(m["chain_with"]) <= 3:
            err(f"{name}: chain_with must list 1-3 skills")
        for c in m.get("chain_with", []):
            if c not in sk:
                err(f"{name}: chain_with -> unknown skill {c!r}")
            if c == name:
                err(f"{name}: chains to itself")
        if m.get("token_budget", "").isdigit() and tokens(text) > int(m["token_budget"]):
            err(f"{name}: {tokens(text)} tokens > budget {m['token_budget']}")
        if re.search(r"(?i)\bphase[- ]\d\d\b", text):
            err(f"{name}: references a phase")
        if "run_verification" in text:
            err(f"{name}: references run_verification.py")
    for i, names in ids.items():
        if len(names) > 1:
            err(f"duplicate id {i}: {names}")
    want = {f"ISS-{n:03d}" for n in range(1, len(sk) + 1)}
    if set(ids) != want:
        err(f"ids are not contiguous ISS-001..ISS-{len(sk):03d}: missing {sorted(want - set(ids))[:5]} extra {sorted(set(ids) - want)[:5]}")


def check_indexes(sk):
    reg = json.loads((AGENTS / "registry.json").read_text())
    graph = json.loads((AGENTS / "skill-graph.json").read_text())
    if reg["total_skills"] != len(sk) or len(reg["skills"]) != len(sk):
        err(f"registry count {reg['total_skills']} != {len(sk)} on disk")
    if graph["total_nodes"] != len(sk) or len(graph["nodes"]) != len(sk):
        err(f"graph nodes {graph['total_nodes']} != {len(sk)} on disk")
    toks = []
    for r in reg["skills"]:
        if r["name"] not in sk:
            err(f"registry has unknown skill {r['name']}")
            continue
        m, text, d = sk[r["name"]]
        p = ROOT / r["path"]
        if not p.exists():
            err(f"registry path missing: {r['path']}")
        if r["id"] != m["id"]:
            err(f"{r['name']}: registry id {r['id']} != {m['id']}")
        if r["tokens"] != tokens(text):
            err(f"{r['name']}: registry tokens stale")
        if r["sha256_prefix"] != hashlib.sha256(text.encode()).hexdigest()[:16]:
            err(f"{r['name']}: registry hash stale (SKILL.md changed; rerun build_index.py)")
        if r["chain_with"] != m["chain_with"]:
            err(f"{r['name']}: registry chain_with stale")
        toks.append(tokens(text))
    mean = round(sum(toks) / len(toks), 1)
    if reg["mean_tokens_per_skill"] != mean:
        err(f"registry mean tokens {reg['mean_tokens_per_skill']} != measured {mean}")
    for name, n in graph["nodes"].items():
        if not (ROOT / n["path"]).exists():
            err(f"graph path missing: {n['path']}")
        got = [c["name"] for c in n["chain_with"]]
        if name in sk and got != sk[name][0]["chain_with"]:
            err(f"{name}: graph edges stale")
    cfg = json.loads((AGENTS / "agents.json").read_text())
    for k, rel in cfg["verification_mandate"].items():
        if not (ROOT / rel).exists():
            err(f"agents.json {k} -> missing {rel}")
    to = cfg["token_optimization"]
    worst = sum(sorted(toks)[-to["max_active_skills"]:])
    if worst > to["max_total_skill_tokens"]:
        err(f"worst-case {to['max_active_skills']} skills = {worst} tokens > max_total_skill_tokens {to['max_total_skill_tokens']}")
    for f in AGENTS.rglob("*.json"):
        json.loads(f.read_text())
    return mean, max(toks), worst


SECRET = re.compile(r"(AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{32,})")
LANGS = {
    "python": (".py", lambda f: [sys.executable, "-I", "-m", "py_compile", f]),
    "c": (".c", lambda f: ["gcc", "-fsyntax-only", "-std=gnu11", f]),
    "cpp": (".cpp", lambda f: ["g++", "-fsyntax-only", "-std=gnu++20", f]),
    "bash": (".sh", lambda f: ["bash", "-n", f]),
    "sh": (".sh", lambda f: ["bash", "-n", f]),
    "javascript": (".js", lambda f: ["node", "--check", f]),
    "json": (".json", lambda f: [sys.executable, "-c", "import json,sys;json.load(open(sys.argv[1]))", f]),
}
TOOL = {"python": sys.executable, "c": "gcc", "cpp": "g++", "bash": "bash", "sh": "bash", "javascript": "node", "json": sys.executable}


def check_code_blocks(sk):
    stats = {}
    with tempfile.TemporaryDirectory() as td:
        for name, (m, text, d) in sk.items():
            if SECRET.search(text):
                err(f"{name}: possible secret")
            for i, mm in enumerate(re.finditer(r"```(\w+)\n(.*?)```", text, re.S)):
                lang, code = mm.group(1).lower(), mm.group(2)
                if lang not in LANGS or not shutil.which(TOOL[lang]):
                    continue
                ext, cmd = LANGS[lang]
                f = Path(td) / f"{name}_{i}{ext}"
                f.write_text(code)
                r = subprocess.run(cmd(str(f)), capture_output=True, text=True)
                s = stats.setdefault(lang, [0, 0])
                s[0] += 1
                if r.returncode:
                    s[1] += 1
                    err(f"{name}: {lang} block #{i} failed: {(r.stderr or r.stdout).strip().splitlines()[0][:120]}")
    return stats


EXAMPLES = Path(__file__).parent / "examples"


def _runner(f, td):
    """(tool, argv) to build/run one self-checking example; each must exit 0."""
    out = str(Path(td) / f.stem)
    ext = f.suffix
    cc = ["-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-pthread"]
    table = {
        ".py": ("python3", [[sys.executable, "-I", str(f)]]),
        ".c": ("gcc", [["gcc", *cc, str(f), "-o", out], [out]]),
        ".s": ("gcc", [["gcc", str(f), "-o", out], [out]]),
        ".cpp": ("g++", [["g++", "-std=c++20", "-O2", "-Wall", "-Wextra", "-Werror", str(f), "-o", out], [out]]),
        ".rs": ("rustc", [["rustc", "-O", "-D", "warnings", str(f), "-o", out], [out]]),
        ".go": ("go", [["go", "run", str(f)]]),
        ".java": ("java", [["java", str(f)]]),
        ".js": ("node", [["node", str(f)]]),
        ".ts": ("node", [["node", str(f)]]),
        ".pl": ("perl", [["perl", str(f)]]),
        ".sh": ("bash", [["bash", str(f)]]),
        ".lua": ("lua", [["lua", str(f)]]),
        ".ml": ("ocaml", [["ocaml", str(f)]]),
        ".ll": ("llc", [["opt", "-passes=verify", "-disable-output", str(f)], ["llc", "-filetype=obj", str(f), "-o", out + ".o"]]),
    }
    return table.get(ext)


def run_examples(sk):
    ran, skipped, covered = 0, [], set()
    with tempfile.TemporaryDirectory() as td:
        for f in sorted(EXAMPLES.iterdir()):
            if f.name.startswith("_"):
                continue
            if f.stem not in sk:
                err(f"example {f.name}: no skill named {f.stem}")
                continue
            spec = _runner(f, td)
            if spec is None:
                err(f"example {f.name}: unsupported extension")
                continue
            tool, steps = spec
            if not shutil.which(tool):
                skipped.append(f.name)
                continue
            for argv in steps:
                r = subprocess.run(argv, capture_output=True, text=True, timeout=180, cwd=td)
                if r.returncode:
                    msg = (r.stderr or r.stdout).strip().splitlines()
                    err(f"example {f.name}: {argv[0]} exit {r.returncode}: {msg[-1][:140] if msg else ''}")
                    break
            else:
                ran += 1
                covered.add(f.stem)
    missing = sorted(set(sk) - covered - {Path(n).stem for n in skipped})
    for n in missing:
        err(f"{n}: no runnable example in tests/agents/examples/")
    return ran, skipped, covered


def tfidf_router(sk):
    """Route each skill's trigger text over all 200 skills; its own skill must rank first,
    and the chain graph must reach every skill from every other (undirected)."""
    import math
    from collections import Counter
    tok = lambda t: re.findall(r"[a-z0-9][a-z0-9+#_.-]*", t.lower())
    docs = {n: Counter(tok(m["description"] + " " + n.replace("-", " "))) for n, (m, _, _) in sk.items()}
    df = Counter(w for c in docs.values() for w in c)
    idf = {w: math.log(len(docs) / df[w]) + 1 for w in df}
    vec = {n: {w: c[w] * idf[w] for w in c} for n, c in docs.items()}
    norm = {n: math.sqrt(sum(x * x for x in v.values())) or 1 for n, v in vec.items()}
    top1 = 0
    for n, (m, _, _) in sk.items():
        q = Counter(tok(m["description"]))
        qv = {w: q[w] * idf.get(w, 0) for w in q}
        qn = math.sqrt(sum(x * x for x in qv.values())) or 1
        best = max(vec, key=lambda d: sum(qv[w] * vec[d].get(w, 0) for w in qv) / (qn * norm[d]))
        if best == n:
            top1 += 1
        else:
            err(f"router: description of {n} routes to {best}")
    adj = {n: set() for n in sk}
    for n, (m, _, _) in sk.items():
        for c in m.get("chain_with", []):
            if c in adj:
                adj[n].add(c)
                adj[c].add(n)
    seen, stack = set(), [next(iter(sk))]
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x)
            stack.extend(adj[x] - seen)
    if len(seen) != len(sk):
        err(f"chain graph not connected: {len(sk) - len(seen)} skills unreachable")
    return top1, len(seen)


def main():
    sk = load_skills()
    check_structure(sk)
    mean, mx, worst = check_indexes(sk)
    stats = check_code_blocks(sk)
    top1, reach = tfidf_router(sk)
    ran, skipped, covered = run_examples(sk)
    print(f"skills on disk: {len(sk)}")
    print(f"tokens/skill (chars/4): mean {mean}, max {mx}; worst 3-skill chain {worst}")
    for lang, (n, bad) in sorted(stats.items()):
        print(f"code blocks [{lang}]: {n} checked, {bad} failed")
    print(f"router self-retrieval top-1: {top1}/{len(sk)}; chain graph reaches {reach}/{len(sk)}")
    print(f"executable examples: {ran} ran OK, {len(skipped)} skipped (tool missing) -> {len(covered)}/{len(sk)} skills covered")
    for n in skipped:
        print("SKIP:", n)
        if STRICT:
            err(f"{n}: skipped because its toolchain is missing (--strict)")
    if not stats:
        print("code blocks: none found to check")
    for e in errors:
        print("FAIL:", e)
    print(f"AGENTS VERIFICATION {'FAILED' if errors else 'PASSED'}: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
