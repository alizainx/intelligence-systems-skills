# Concept demo: wait on a predicate (event-driven poll with deadline), never a fixed sleep.
import threading, time
state = {"hydrated": False}
threading.Timer(0.05, lambda: state.update(hydrated=True)).start()
def wait_for(pred, timeout=2.0, step=0.005):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if pred(): return True
        time.sleep(step)
    return False
t0 = time.monotonic()
assert wait_for(lambda: state["hydrated"]) and time.monotonic() - t0 < 1.0
assert not wait_for(lambda: False, timeout=0.05)                 # bounded: fails fast instead of hanging
print("OK")
