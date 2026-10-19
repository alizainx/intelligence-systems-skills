# Concept demo: attack-tree cost -- OR takes the cheapest child, AND sums children.
def cost(n):
    if isinstance(n, (int, float)): return n
    op, kids = n; c = [cost(k) for k in kids]
    return min(c) if op == "OR" else sum(c)
tree = ("OR", [("AND", [5, 10]), 20, ("AND", [3, ("OR", [4, 30])])])
assert cost(tree) == 7                            # cheapest path: 3 + 4
mitigated = ("OR", [("AND", [5, 10]), 20, ("AND", [3, ("OR", [40, 30])])])
assert cost(mitigated) == 15                      # hardening a leaf raises the attacker's cost
print("OK")
