# Concept demo: link/monitor -- a crashing worker is observed by its parent, which restarts it.
import subprocess, sys
def run_worker(code): return subprocess.run([sys.executable, "-I", "-c", code]).returncode
assert run_worker("raise SystemExit(0)") == 0
down = run_worker("raise RuntimeError('crash')")
assert down != 0                                # parent sees the 'DOWN' signal as an exit status
assert run_worker("print()") == 0               # restarted worker is healthy
print("OK")
