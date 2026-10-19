# Concept demo: one_for_one supervisor with restart intensity (max_restarts in max_seconds).
class Supervisor:
    def __init__(s, max_restarts): s.max, s.restarts, s.alive = max_restarts, 0, True
    def child_crashed(s):
        s.restarts += 1
        if s.restarts > s.max: s.alive = False      # escalate: supervisor itself terminates
sup = Supervisor(3)
for _ in range(3): sup.child_crashed()
assert sup.alive and sup.restarts == 3
sup.child_crashed()
assert not sup.alive
print("OK")
