# Concept demo: tri-colour marking with a Dijkstra insertion barrier never loses a live object.
def collect(use_barrier):
    heap = {"root": ["a"], "a": [], "b": []}; white, grey, black = set(heap), [], set()
    def shade(x):
        if x in white: white.discard(x); grey.append(x)
    shade("root")
    steps = 0
    while grey:
        o = grey.pop(); black.add(o)
        for c in heap[o]: shade(c)
        if steps == 0:                             # mutator runs mid-mark: move b under already-black root
            heap["root"].append("b"); heap["b"] = []
            if use_barrier: shade("b")
        steps += 1
    return "b" in black
assert collect(True) and not collect(False)
print("OK")
