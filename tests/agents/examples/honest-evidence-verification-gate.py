# Concept demo: a claim is VERIFIED only when backed by an executed command with exit 0 and captured output.
def status(claim):
    ev = claim.get("evidence")
    if ev and ev.get("exit_code") == 0 and ev.get("stdout") and ev.get("command"): return "VERIFIED"
    if ev and ev.get("exit_code", 0) != 0: return "FAILED"
    return "UNVERIFIED"
assert status({"text": "tests pass", "evidence": {"command": "pytest", "exit_code": 0, "stdout": "5 passed"}}) == "VERIFIED"
assert status({"text": "tests pass"}) == "UNVERIFIED"
assert status({"text": "tests pass", "evidence": {"command": "pytest", "exit_code": 1, "stdout": "1 failed"}}) == "FAILED"
assert status({"text": "x", "evidence": {"command": "true", "exit_code": 0, "stdout": ""}}) == "UNVERIFIED"   # empty output proves nothing
print("OK")
