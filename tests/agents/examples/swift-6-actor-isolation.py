# Concept demo: actor isolation serialises mutation; weak refs break retain cycles.
import asyncio, gc, weakref
class Counter:
    def __init__(s): s.n, s.lock = 0, asyncio.Lock()
    async def inc(s):
        async with s.lock:
            v = s.n; await asyncio.sleep(0); s.n = v + 1
async def main():
    c = Counter(); await asyncio.gather(*(c.inc() for _ in range(100))); assert c.n == 100
asyncio.run(main())
class Node:
    def __init__(s): s.parent = None
p, c = Node(), Node(); c.parent = weakref.ref(p); p.child = c
r = weakref.ref(p); del p; gc.collect()
assert r() is None
print("OK")
