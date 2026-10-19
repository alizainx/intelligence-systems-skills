# Concept demo: proper tail calls (trampoline) + dynamic-wind (finally) cleanup.
def tramp(f, *a):
    r = f(*a)
    while callable(r): r = r()
    return r
loop = lambda n, acc=0: acc if n == 0 else (lambda: loop(n - 1, acc + 1))
assert tramp(loop, 1_000_000) == 1_000_000
log = []
try:
    try: log.append("in"); raise RuntimeError
    finally: log.append("out")
except RuntimeError: pass
assert log == ["in", "out"]
print("OK")
