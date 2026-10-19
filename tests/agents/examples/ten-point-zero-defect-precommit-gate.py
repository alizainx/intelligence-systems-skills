# Concept demo: a pre-commit gate that rejects diffs containing banned constructs.
import re
BANNED = {r"\bstrcpy\s*\(": "unbounded copy", r"\bgets\s*\(": "gets", r"\beval\s*\(": "eval", r"(?i)(api[_-]?key|password)\s*=\s*['\"][^'\"]{6,}": "hardcoded secret", r"\bsystem\s*\(": "shell injection"}
def gate(diff): return [why for pat, why in BANNED.items() if re.search(pat, diff)]
assert gate("+ strcpy(dst, src);") == ["unbounded copy"]
assert gate('+ password = "hunter2hunter2"') == ["hardcoded secret"]
assert gate("+ snprintf(dst, n, \"%s\", src);") == []
print("OK")
