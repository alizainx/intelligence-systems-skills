# Concept demo: weighted vruntime fairness -- weight 2:1 tasks get CPU 2:1.
tasks = {"A": [0.0, 2], "B": [0.0, 1]}; got = {"A": 0, "B": 0}
for _ in range(3000):
    t = min(tasks, key=lambda k: tasks[k][0])
    tasks[t][0] += 1.0 / tasks[t][1]; got[t] += 1
assert abs(got["A"] / got["B"] - 2) < 0.02
print("OK")
