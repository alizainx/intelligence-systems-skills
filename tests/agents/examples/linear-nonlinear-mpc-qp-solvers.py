# Concept demo: receding-horizon MPC with input clipping keeps x bounded for an unstable plant; projected gradient solves the box-QP.
a, b, N = 1.1, 1.0, 8; umax = 1.0
def plan(x0, iters=1500, lr=0.01):
    u = [0.0] * N
    for _ in range(iters):
        xs = [x0]
        for k in range(N): xs.append(a * xs[-1] + b * u[k])
        grad = [0.2 * u[k] + b * sum(2 * xs[j] * a ** (j - k - 1) for j in range(k + 1, N + 1)) for k in range(N)]
        u = [max(-umax, min(umax, ui - lr * gi)) for ui, gi in zip(u, grad)]
    return u
x = 3.0
for _ in range(15):
    u0 = plan(x)[0]; assert abs(u0) <= umax + 1e-12; x = a * x + b * u0
assert abs(x) < 0.5
print("OK")
