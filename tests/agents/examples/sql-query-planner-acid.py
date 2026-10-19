import sqlite3
c = sqlite3.connect(":memory:")
c.execute("create table t(id integer primary key, v int not null)")
c.executemany("insert into t(v) values (?)", [(i,) for i in range(1000)])
c.execute("create index iv on t(v)")
c.commit()
plan = " ".join(r[3] for r in c.execute("explain query plan select id from t where v = 5"))
assert "iv" in plan, plan
try:
    with c:
        c.execute("insert into t(v) values (1)")
        c.execute("insert into t(v) values (null)")
except sqlite3.IntegrityError:
    pass
assert c.execute("select count(*) from t").fetchone()[0] == 1000  # atomic rollback
print("OK")
