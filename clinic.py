"""Small, reproducible SQL exercises. Only run your own local SQL."""
import sqlite3
from pathlib import Path

cases = [
    ("same price", [3000,3000], [(1,500),(1,1000)], (6000,4500)),
    ("no refunds", [125,825], [], (950,950)),
    ("equal credits", [100], [(1,50),(1,50)], (100,0)),
    ("two customers", [999,200], [(1,9),(2,100),(2,10)], (1199,1080)),
    ("empty", [], [], (0,0)),
]
path = Path(__file__).with_name("answer.sql")
if not path.exists():
    path = path.with_name("solution.sql")
print("Checking", path.name)
query = path.read_text(encoding="utf-8-sig")
failed = 0
for label, amounts, credits, expected in cases:
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE orders(id INTEGER PRIMARY KEY, cents INTEGER NOT NULL);
        CREATE TABLE refunds(order_id INTEGER, cents INTEGER NOT NULL);
    """)
    db.executemany("INSERT INTO orders VALUES (?,?)", enumerate(amounts,1))
    db.executemany("INSERT INTO refunds VALUES (?,?)", credits)
    if label == "same price":
        join = " FROM orders o LEFT JOIN refunds r ON o.id=r.order_id"
        print(db.execute("SELECT o.id,o.cents,r.cents"+join).fetchall())
        print("SUM vs SUM(DISTINCT)", db.execute(
            "SELECT SUM(o.cents), SUM(DISTINCT o.cents)"+join).fetchone())
    got = db.execute(query).fetchall()
    db.close()
    ok = got == [expected]
    failed += int(not ok)
    print("PASS" if ok else "FAIL", label, got, "expected", expected)
raise SystemExit(int(failed > 0))
