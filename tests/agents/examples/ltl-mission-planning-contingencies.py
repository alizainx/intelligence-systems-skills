# Concept demo: evaluate G(p -> F q) and G !bad on finite traces.
def G_implies_F(trace, p, q): return all(not p(s) or any(q(t) for t in trace[i:]) for i, s in enumerate(trace))
never = lambda trace, bad: not any(bad(s) for s in trace)
ok = ["start", "request", "work", "done"]; stuck = ["start", "request", "work"]
assert G_implies_F(ok, lambda s: s == "request", lambda s: s == "done")
assert not G_implies_F(stuck, lambda s: s == "request", lambda s: s == "done")
assert never(ok, lambda s: s == "crash") and not never(ok + ["crash"], lambda s: s == "crash")
print("OK")
