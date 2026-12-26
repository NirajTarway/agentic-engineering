"""Scorecard for this lab. Run from the lab folder: python check.py   (standard library only)"""
import importlib, json, pathlib, re, subprocess, sys, tempfile

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
RESULTS = []


def check(name, fn, hint=""):
    why = ""
    try:
        ok = bool(fn())
    except Exception as e:  # a crash is a failed check, with the reason shown
        ok, why = False, f" [{type(e).__name__}: {str(e)[:120]}]"
    RESULTS.append(ok)
    print(("✔ " if ok else "✘ ") + name + ("" if ok else f"\n    hint: {hint}{why}"))


def raises(kind, fn):
    try:
        fn()
    except kind as e:
        return str(e) or True
    return False


def doc(name):
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def section(text, title):
    m = re.search(rf"^##[ \t]+{re.escape(title)}[ \t]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def filled(text, titles, words=12):
    """Every section exists, has enough words and no leftover hint."""
    return "(write here" not in text and all(len(re.findall(r"\w+", section(text, t))) >= words for t in titles)


import sqlite3
from datetime import date
import apps
from apps import V1, V2, V3
M, F = importlib.import_module("migrate"), importlib.import_module("flags")


def cols(con):
    return [r[1] for r in con.execute("PRAGMA table_info(customers)")]


def ready():
    """A database after expand, with version 1 gone and everything copied."""
    con = apps.seed()
    M.expand(con)
    for _ in range(50):  # a backfill that never ends must not hang the check
        if not M.backfill(con):
            return con
    raise RuntimeError("backfill never returns 0")


def _expand():
    con = apps.seed()
    M.expand(con); M.expand(con)
    V1.save(con, 300, "Ana"); V2.save(con, 301, "Ben")
    return cols(con) == ["id", "name", "display_name"] and V2.read(con, 300) == "Ana" and V1.read(con, 301) == "Ben" and V1.read(con, 7) == V2.read(con, 7) == "Customer 7"
check("after expand (twice is fine), version 1 and version 2 both work", _expand, "add the column only if it is missing")


def _batches():
    con = apps.seed()
    M.expand(con)
    seen = []
    for _ in range(4):
        seen.append(M.backfill(con, 100))
        if V1.read(con, 250) != "Customer 250" or V2.read(con, 250) != "Customer 250":
            return False
    return seen == [100, 100, 50, 0] and M.backfill(con, 7) == 0
check("backfill works in batches and a second run changes nothing", _batches, "250 customers in batches of 100: 100, 100, 50, 0")


def _keeps():
    con = apps.seed(3)
    M.expand(con); V2.save(con, 2, "New"); con.execute("UPDATE customers SET name = 'Old' WHERE id = 2")
    return M.backfill(con) == 2 and V2.read(con, 2) == "New"
check("backfill never overwrites a display_name that is already there", _keeps, "only rows where display_name IS NULL")


def _problems():
    con = apps.seed(5)
    M.expand(con); V2.save(con, 2, "Mia"); V1.save(con, 2, "Mia Lang"); M.backfill(con, 3)
    return M.copy_problems(con) == {"empty": [5], "different": [2]} and M.copy_problems(ready()) == {"empty": [], "different": []}
check("a late write by version 1 is found", _problems, "row 2 was written by version 2, then changed by version 1")


def _gate():
    con = apps.seed(5)
    M.expand(con)
    before = M.can_start_v3(con, {"v2"})
    good = ready()
    return before is False and M.can_start_v3(good, {"v2"}) is True and M.can_start_v3(good, {"v1", "v2"}) is False
check("version 3 may start only when version 1 is gone and the copy is complete", _gate, "both conditions")


def _together():
    con = ready()
    V3.save(con, 400, "Cem"); V2.save(con, 401, "Dua")
    return V2.read(con, 400) == "Cem" and V3.read(con, 401) == "Dua"
check("version 2 and version 3 work side by side", _together, "nothing to do here if expand and backfill are right")


def _refuses():
    con, half = ready(), apps.seed(5)
    M.expand(half); M.backfill(half, 2)
    a, b, c = raises(RuntimeError, lambda: M.contract(con, {"v1"})), raises(RuntimeError, lambda: M.contract(con, {"v2", "v3"})), raises(RuntimeError, lambda: M.contract(half, {"v3"}))
    return all((a, b, c)) and "v1" in str(a) and "name" in cols(con) and "name" in cols(half)
check("contract refuses while old versions run or rows are not copied", _refuses, "check first, drop last; say why")


def _contract():
    con = ready()
    V3.save(con, 5, "Renamed by v3")  # now the two columns differ, and that is fine: version 3 no longer writes the old one
    M.contract(con, {"v3"})
    return cols(con) == ["id", "display_name"] and V3.read(con, 5) == "Renamed by v3" and raises(sqlite3.OperationalError, lambda: V1.read(con, 1)) and raises(sqlite3.OperationalError, lambda: V2.read(con, 1))
check("after contract only version 3 works: this is the point of no return", _contract, "ALTER TABLE customers DROP COLUMN name")
T = date(2026, 12, 26)
FL = {"new-export": {"percent": 25, "until": date(2027, 1, 31), "owner": "Ben"}, "old-menu": {"percent": 100, "until": date(2026, 11, 30), "owner": "Ana"}, "today": {"percent": 100, "until": T, "owner": "Ana"}}
check("is_on: unknown and expired flags are off, the last day still counts", lambda: F.is_on(FL, "nope", "u1", T) is False and F.is_on(FL, "old-menu", "u1", T) is False and F.is_on(FL, "today", "u1", T) is True, "fail towards the old behaviour")


def _share():
    users = [f"u{i}" for i in range(2000)]
    on = lambda p: {u for u in users if F.is_on({"x": {"percent": p, "until": T, "owner": "a"}}, "x", u, T)}
    ten, half = on(10), on(50)
    other = {u for u in users if F.is_on({"y": {"percent": 50, "until": T, "owner": "a"}}, "y", u, T)}  # another flag, other users
    return 140 <= len(ten) <= 260 and 900 <= len(half) <= 1100 and ten < half and on(0) == set() and on(10) == ten and other != half
check("is_on: a stable share of users that only grows", _share, "hash of '<name>:<user>' modulo 100, not random, not hash(), and different for each flag")
check("expired lists forgotten flags with their owners", lambda: F.expired(FL, T) == [("old-menu", "Ana")] and F.expired({}, T) == [], "today > until")
P = doc("PLAN.md")
check("PLAN.md: four sections; the final step is named and approved by a person", lambda: filled(P, ["Steps", "How to go back", "The final step", "What we check"]) and len(re.findall(r"^\s*\d+\.", section(P, "Steps"), re.M)) >= 5 and "contract" in section(P, "The final step").lower() and re.search(r"approv", section(P, "The final step"), re.I), "at least five numbered steps; name the contract step and who approves it")

passed = sum(RESULTS)
print(f"\n{passed}/{len(RESULTS)} checks passed")
sys.exit(0 if passed == len(RESULTS) else 1)
