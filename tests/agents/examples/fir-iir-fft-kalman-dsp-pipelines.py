import cmath, math
def fft(a):
    n = len(a)
    if n == 1: return a
    e, o = fft(a[0::2]), fft(a[1::2])
    t = [cmath.exp(-2j * math.pi * k / n) * o[k] for k in range(n // 2)]
    return [e[k] + t[k] for k in range(n // 2)] + [e[k] - t[k] for k in range(n // 2)]
N, k0 = 64, 5
x = [math.sin(2 * math.pi * k0 * n / N) for n in range(N)]
mag = [abs(v) for v in fft(x)]
assert max(range(N // 2), key=mag.__getitem__) == k0
assert abs(sum(v * v for v in x) - sum(m * m for m in mag) / N) < 1e-9   # Parseval
print("OK")
