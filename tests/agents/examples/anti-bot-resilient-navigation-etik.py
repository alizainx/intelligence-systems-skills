# Concept demo: RFC 9309 robots.txt rules honoured; exponential backoff with cap and jitter-free determinism.
from urllib.robotparser import RobotFileParser
rp = RobotFileParser(); rp.parse("User-agent: *\nDisallow: /private/\nCrawl-delay: 2\n".splitlines())
assert rp.can_fetch("bot", "https://x.test/public/a") and not rp.can_fetch("bot", "https://x.test/private/a")
assert rp.crawl_delay("bot") == 2
backoff = lambda n, base=1, cap=30: min(cap, base * 2 ** n)
assert [backoff(n) for n in range(7)] == [1, 2, 4, 8, 16, 30, 30]
print("OK")
