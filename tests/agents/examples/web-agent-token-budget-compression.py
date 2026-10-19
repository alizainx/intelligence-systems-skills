# Concept demo: sliding-window pruning keeps the task + latest K observations under a token budget; loops are collapsed.
tok = lambda s: len(s) // 4 + 1
def compress(task, obs, budget, k=3):
    out = []
    for o in obs[-k:]:
        if out and out[-1] == o: continue                          # repeated observation -> drop (loop)
        out.append(o)
    while sum(tok(x) for x in [task] + out) > budget and out: out.pop(0)
    return [task] + out
hist = ["page " + "x" * 400] * 10 + ["clicked buy"]
c = compress("buy the item", hist, 150)
assert c[0] == "buy the item" and c[-1] == "clicked buy" and sum(tok(x) for x in c) <= 150
print("OK")
