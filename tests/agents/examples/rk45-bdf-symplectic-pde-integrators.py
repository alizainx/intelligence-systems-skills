def energy(q, p): return 0.5 * (p * p + q * q)
def run(method, h=0.1, n=5000):
    q, p = 1.0, 0.0
    for _ in range(n):
        if method == "euler": q, p = q + h * p, p - h * q
        else: p -= h * q; q += h * p                # symplectic Euler
    return energy(q, p)
assert run("euler") > 1e6                           # explicit Euler blows up
assert abs(run("sympl") - 0.5) < 0.1                # symplectic stays bounded near E0
print("OK")
