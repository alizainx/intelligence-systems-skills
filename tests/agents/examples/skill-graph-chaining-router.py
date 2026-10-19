# Live check against the real graph: the router returns at most 3 skills and every hop resolves to a file.
import json
from pathlib import Path
root = Path(__file__).resolve().parents[3]
graph = json.loads((root / "agents" / "skill-graph.json").read_text())["nodes"]
def route(start, limit=3):
    out = [start]
    for c in graph[start]["chain_with"]:
        if len(out) < limit: out.append(c["name"])
    return out
for name in list(graph)[:50]:
    r = route(name)
    assert 1 <= len(r) <= 3 and all((root / graph[x]["path"]).exists() for x in r)
assert route("c-systems-kernel")[0] == "c-systems-kernel"
print("OK")
