# Concept demo: inline hook = replace entry with a trampoline that runs onEnter/onLeave around the original.
import types
log = []
def target(x): return x + 1
orig = target.__code__
def hook(fn, on_enter, on_leave):
    saved = types.FunctionType(fn.__code__, fn.__globals__)
    def tramp(*a):
        on_enter(a); r = saved(*a); on_leave(r); return r
    return tramp
target_hooked = hook(target, lambda a: log.append(("in", a)), lambda r: log.append(("out", r)))
assert target_hooked(1) == 2 and log == [("in", (1,)), ("out", 2)]
assert target(1) == 2 and target.__code__ is orig
print("OK")
