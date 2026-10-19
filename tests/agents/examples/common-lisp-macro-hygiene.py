# Concept demo: variable capture by a naive macro vs a gensym'd expansion.
import itertools
_g = itertools.count()
def gensym(): return f"g{next(_g)}"
def swap_naive(a, b): return f"tmp = {a}; {a} = {b}; {b} = tmp"
def swap_hygienic(a, b): t = gensym(); return f"{t} = {a}; {a} = {b}; {b} = {t}"
env = {"tmp": 1, "y": 2}; exec(swap_naive("tmp", "y"), env)
assert (env["tmp"], env["y"]) != (2, 1)         # user variable named tmp is captured -> wrong result
env = {"tmp": 1, "y": 2}; exec(swap_hygienic("tmp", "y"), env)
assert (env["tmp"], env["y"]) == (2, 1)
print("OK")
