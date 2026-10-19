# Concept demo: a locator must match exactly one element (strict mode); role/test-id beat positional selectors.
from html.parser import HTMLParser
class Q(HTMLParser):
    def __init__(s): super().__init__(); s.els = []
    def handle_starttag(s, t, a): s.els.append((t, dict(a)))
html = '<div><button data-testid="buy">Buy</button><button>Cancel</button><a role="link" href="/x">x</a></div>'
q = Q(); q.feed(html)
by_testid = lambda v: [e for e in q.els if e[1].get("data-testid") == v]
assert len(by_testid("buy")) == 1
assert len([e for e in q.els if e[0] == "button"]) == 2        # bare tag is ambiguous -> must be refused
def strict(matches):
    if len(matches) != 1: raise LookupError(f"{len(matches)} matches")
    return matches[0]
try: strict([e for e in q.els if e[0] == "button"]); raise SystemExit("ambiguous locator accepted")
except LookupError: pass
print("OK")
