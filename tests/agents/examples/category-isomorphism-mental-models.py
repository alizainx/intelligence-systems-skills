# Concept demo: functor and monad laws, checked on lists and an Option type.
import itertools
fmap = lambda f, xs: [f(x) for x in xs]
f, g = (lambda x: x + 1), (lambda x: x * 2)
for xs in ([], [1], [1, 2, 3]):
    assert fmap(lambda x: x, xs) == xs and fmap(lambda x: g(f(x)), xs) == fmap(g, fmap(f, xs))
unit = lambda x: ("Some", x); bind = lambda m, k: m if m is None else k(m[1])
h = lambda x: unit(x + 1) if x < 10 else None; k = lambda x: unit(x * 2)
for x in (1, 9, 10):
    assert bind(unit(x), h) == h(x)                                    # left identity
    m = h(x); assert bind(m, unit) == m                                # right identity
    assert bind(bind(unit(x), h), k) == bind(unit(x), lambda y: bind(h(y), k))   # associativity
print("OK")
