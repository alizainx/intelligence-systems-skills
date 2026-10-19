# Concept demo: FSRS power-law forgetting curve is 0.9 at t = S; prerequisites topologically ordered.
DECAY, FACTOR = -0.5, 19 / 81
R = lambda t, S: (1 + FACTOR * t / S) ** DECAY
assert abs(R(10, 10) - 0.9) < 1e-12 and R(5, 10) > R(10, 10) > R(30, 10)
deps = {"limits": [], "derivative": ["limits"], "integral": ["derivative"], "ode": ["integral", "derivative"]}
order = []
def visit(n):
    if n in order: return
    for d in deps[n]: visit(d)
    order.append(n)
for n in deps: visit(n)
assert all(order.index(d) < order.index(n) for n in deps for d in deps[n])
print("OK")
