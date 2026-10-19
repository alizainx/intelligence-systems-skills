import sqlite3
c = sqlite3.connect(":memory:"); c.execute("create table u(n text, secret text)"); c.execute("insert into u values ('bob','s3')")
evil = "x' OR '1'='1"
assert len(c.execute(f"select * from u where n='{evil}'").fetchall()) == 1   # string concat is injectable
assert c.execute("select * from u where n=?", (evil,)).fetchall() == []        # bound parameter is not
import html
assert html.escape('<script>"x"</script>') == "&lt;script&gt;&quot;x&quot;&lt;/script&gt;"
print("OK")
