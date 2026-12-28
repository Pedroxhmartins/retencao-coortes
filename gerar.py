import json
import random
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sample():
    rng = random.Random(42)
    for month, size in enumerate([120, 96, 145, 160, 137, 185], start=1):
        for user in range(size):
            cid = f"{month}-{user}"
            yield cid, f"2026-{month:02d}-02", "paid"
            for offset in range(1, 7-month):
                chance = 0.49 - 0.063*offset + 0.017*month
                day = f"2026-{month+offset:02d}-12"
                if rng.random() < chance:
                    yield cid, day, "paid"
                    if user % 5 == 0:
                        yield cid, day, "paid"
                elif user % 4 == 0:
                    yield cid, day, "cancelled"


def analyze(rows, cutoff):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE orders(customer TEXT, purchased TEXT, status TEXT)")
        db.executemany("INSERT INTO orders VALUES (?,?,?)", rows)
        sql = (ROOT / "coortes.sql").read_text(encoding="utf-8")
        result = {}
        for cohort, size, offset, active in db.execute(sql, {"cutoff": cutoff}):
            entry = result.setdefault(cohort, {"month": cohort, "size": size, "values": []})
            entry["values"].append(active)
        return list(result.values())


if __name__ == "__main__":
    report = analyze(sample(), "2026-06")
    template = (ROOT / "painel.html").read_text(encoding="utf-8")
    html = template.replace("/*RESULT*/[]", json.dumps(report).replace("<", r"\u003c"))
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print(json.dumps(report, indent=2))
