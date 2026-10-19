# Concept demo (real kernel feature): no_new_privs can be set and cannot be undone.
import ctypes, os
libc = ctypes.CDLL(None, use_errno=True)
PR_SET_NO_NEW_PRIVS, PR_GET_NO_NEW_PRIVS = 38, 39
assert libc.prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) == 0
assert libc.prctl(PR_GET_NO_NEW_PRIVS, 0, 0, 0, 0) == 1
assert libc.prctl(PR_SET_NO_NEW_PRIVS, 0, 0, 0, 0) == -1      # cannot be cleared again
allow = {"read", "write", "exit_group"}
assert "execve" not in allow and "openat" not in allow           # default-deny allowlist
print("OK")
