"""Create data/tally.db: Tally's sample data as a SQLite database. Standard library only.

    python make_db.py
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

ROWS = [
    ("Asha", "Pizza night", 2400, "2026-01-03"), ("Ben", "Taxi home", 1850, "2026-01-03"),
    ("Cy", "Coffee", 450, "2026-01-04"), ("Asha", "Train tickets", 6200, "2026-01-05"),
    ("Ben", "Groceries, weekly", 8123, "2026-01-06"), ("Cy", "Taxi to airport", 3900, "2026-01-08"),
    ("Asha", "Lunch", 1350, "2026-01-09"), ("Ben", "Café stop", 5, "2026-01-09"),
    ("Cy", "Hotel", 15500, "2026-01-10"), ("Asha", "Taxi", 1200, "2026-01-11"),
    ("Ben", "Museum", 2000, "2026-01-12"), ("Cy", "Dinner", 5600, "2026-01-12"),
    ("Asha", "Flight", 21000, "2026-01-14"), ("Ben", "Bus pass", 3000, "2026-01-15"),
    ("Cy", "Coffee", 380, "2026-01-16"), ("Asha", "Gift", 2750, "2026-01-17"),
    ("Ben", "Pizza", 1900, "2026-01-18"), ("Cy", "Taxi", 990, "2026-01-19"),
    ("Asha", "Dinner", 4800, "2026-01-20"), ("Ben", "Train", 4100, "2026-01-21"),
]


def build(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.unlink()
    con = sqlite3.connect(path)
    con.execute("CREATE TABLE expenses (id INTEGER PRIMARY KEY, payer TEXT NOT NULL, description TEXT NOT NULL,"
                " amount_cents INTEGER NOT NULL, spent_on TEXT NOT NULL)")
    con.executemany("INSERT INTO expenses (payer, description, amount_cents, spent_on) VALUES (?, ?, ?, ?)", ROWS)
    con.commit()
    con.close()


def truths() -> dict[str, str]:
    """The correct answers to the lab's three questions, computed from ROWS."""
    total = sum(r[2] for r in ROWS)
    by: dict[str, int] = {}
    for r in ROWS:
        by[r[0]] = by.get(r[0], 0) + r[2]
    top = max(by, key=lambda k: (by[k], k))
    taxis = sum(1 for r in ROWS if "taxi" in r[1].lower())
    return {"Q1": f"{total // 100}.{total % 100:02d}", "Q2": top, "Q3": str(taxis)}


if __name__ == "__main__":
    build(Path(__file__).resolve().parent / "data" / "tally.db")
    print("created data/tally.db with", len(ROWS), "expenses")
