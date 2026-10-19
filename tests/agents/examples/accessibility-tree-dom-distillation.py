from html.parser import HTMLParser
html = "<html><head><style>.a{}</style><script>x()</script></head><body><div><div><button id=b>Buy</button></div></div><div class=ad></div><a href='/x'>Link</a><input name=q></body></html>"
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out = []; s.skip = 0; s.cur = None
    def handle_starttag(s, t, a):
        if t in ("script", "style"): s.skip += 1
        if t in ("button", "a", "input"): s.cur = len(s.out); s.out.append([t, dict(a).get("id") or dict(a).get("name") or dict(a).get("href"), ""])
    def handle_endtag(s, t):
        if t in ("script", "style"): s.skip -= 1
    def handle_data(s, d):
        if not s.skip and s.cur is not None and d.strip(): s.out[s.cur][2] += d.strip()
p = P(); p.feed(html)
tree = "\n".join(f"[{i}] {t} {k} {x}".strip() for i, (t, k, x) in enumerate(p.out))
assert [t for t, _, _ in p.out] == ["button", "a", "input"] and len(tree) < len(html) * 0.5
print("OK")
