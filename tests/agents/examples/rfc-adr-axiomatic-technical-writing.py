# Concept demo: lint an ADR for required sections and RFC 2119 keyword discipline.
import re
adr = "# ADR-7: Use WAL\n## Status\nAccepted\n## Context\nCrash safety is required.\n## Decision\nWe MUST fsync before ack.\n## Consequences\nHigher write latency.\n"
required = ["Status", "Context", "Decision", "Consequences"]
heads = re.findall(r"^## (.+)$", adr, re.M)
assert heads == required
assert re.search(r"\b(MUST|SHOULD|MAY)\b", adr) and not re.search(r"\b(must|should)\b", adr)
assert not [h for h in required if h not in heads]
print("OK")
