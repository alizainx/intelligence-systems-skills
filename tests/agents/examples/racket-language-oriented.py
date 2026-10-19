# Concept demo: higher-order contracts assign blame to the violating party.
def contract(f, dom, rng):
    def w(x):
        if not dom(x): raise TypeError("blame: caller")
        r = f(x)
        if not rng(r): raise TypeError("blame: function")
        return r
    return w
inc = contract(lambda x: x + 1, lambda x: isinstance(x, int), lambda r: r > 0)
assert inc(1) == 2
for arg, who in (("a", "caller"), (-5, "function")):
    try: inc(arg); raise SystemExit("no contract")
    except TypeError as e: assert who in str(e)
print("OK")
