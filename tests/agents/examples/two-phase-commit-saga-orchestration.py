def two_pc(votes):
    return "COMMIT" if all(votes) else "ABORT"
assert two_pc([True, True, True]) == "COMMIT"
assert two_pc([True, False, True]) == "ABORT"
def saga(steps, fail_at):
    done, comp = [], []
    for i, (do, undo) in enumerate(steps):
        if i == fail_at:
            for u in reversed(done): comp.append(u)
            return comp
        done.append(undo)
    return comp
steps = [(f"do{i}", f"undo{i}") for i in range(4)]
assert saga(steps, 3) == ["undo2", "undo1", "undo0"]  # compensations run in reverse order
assert saga(steps, 9) == []
print("OK")
