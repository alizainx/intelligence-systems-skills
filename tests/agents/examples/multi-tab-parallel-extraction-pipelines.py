# Concept demo: bounded concurrency -- never more than N workers in flight, all results collected.
import threading, time
from concurrent.futures import ThreadPoolExecutor
live = peak = 0; lock = threading.Lock()
def job(i):
    global live, peak
    with lock: live += 1; peak = max(peak, live)
    time.sleep(0.01)
    with lock: live -= 1
    return i * i
with ThreadPoolExecutor(max_workers=3) as ex: res = list(ex.map(job, range(20)))
assert res == [i * i for i in range(20)] and peak <= 3
print("OK")
