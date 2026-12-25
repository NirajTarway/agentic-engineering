"""Check script for M08-02. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import usage_model  # noqa: E402

PLACEHOLDER = "(write here)"
APPROACHES = ["long session", "focused sessions", "parallel workers"]
results: list[tuple[bool, str, str]] = []


def check(ok, name, hint=""):
    results.append((bool(ok), name, hint))
    return bool(ok)


def words(t: str) -> int:
    return len(re.findall(r"\w+", t.replace(PLACEHOLDER, "")))


def section(text: str, name: str) -> str:
    m = re.search(rf"^##[ \t]+{re.escape(name)}[^\n]*$(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def num(s: str):
    try:
        return float(s.replace(",", "").strip())
    except ValueError:
        return None


def parse_rows(text: str) -> dict[str, list[str]]:
    rows = {}
    for line in section(text, "Results").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 7 and cells[0].lower() in APPROACHES:
            rows[cells[0].lower()] = cells[1:]
    return rows


def main() -> int:
    # 1. the task itself
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(ROOT / "pyproject.toml"),
                        "--rootdir", str(ROOT), "tests", "acceptance"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    tail = (p.stdout.strip().splitlines() or [""])[-1]
    check(p.returncode == 0, "the stats task is done: pytest tests acceptance passes", tail)
    check((ROOT / "tests" / "test_stats.py").exists(), "your own tests are in tests/test_stats.py", "write at least one test of your own")

    # 2. COST.md
    cp = ROOT / "COST.md"
    text = cp.read_text(encoding="utf-8") if cp.exists() else ""
    check(bool(text.strip()) and PLACEHOLDER not in text, "COST.md exists with no placeholders left",
          "copy COST.template.md to COST.md and fill it in")
    check(words(section(text, "Prediction")) >= 15, "the Prediction is written (15+ words)", "predict BEFORE you measure")
    rows = parse_rows(text)
    check(len(rows) == 3, "the Results table has the three approach rows", "rows: long session, focused sessions, parallel workers")

    good_numbers, totals_ok, sources = True, True, []
    for a in APPROACHES:
        r = rows.get(a)
        if not r:
            good_numbers = totals_ok = False
            continue
        usage, attempts, agent, review, total, source = r
        if not ((usage.lower() == "n/a") or (num(usage) is not None and num(usage) >= 0)):
            good_numbers = False
        if num(attempts) is None or num(attempts) < 1 or num(agent) is None or num(review) is None or num(total) is None:
            good_numbers = False
        elif abs(num(agent) + num(review) - num(total)) > 0.5:
            totals_ok = False
        sources.append(source.lower())
    check(len(rows) == 3 and good_numbers, "every row has numbers (usage or n/a, attempts, minutes)",
          "usage is a number or n/a; attempts >= 1; minutes are numbers")
    check(len(rows) == 3 and totals_ok, "Total min = Agent min + Review min in every row", "add the two columns")
    check(sources.count("measured") >= 2 and all(s in {"measured", "estimated"} for s in sources),
          "at least two rows are measured (the rest estimated)", "Source is measured or estimated")

    mm = re.search(r"model:\s*long\s*=\s*([\d,]+)\s+focused\s*=\s*([\d,]+)", text)
    want = (usage_model.session_tokens(30), 3 * usage_model.session_tokens(10))
    got = (int(mm.group(1).replace(",", "")), int(mm.group(2).replace(",", ""))) if mm else None
    check(got == want, "the Model check numbers match usage_model.py", f"expected long={want[0]} focused={want[1]}")

    check(words(section(text, "What surprised me")) >= 20 and re.search(r"review", section(text, "What surprised me"), re.I) is not None,
          "'What surprised me' is written (20+ words) and mentions review time", "the hidden cost is your own review time")
    rec = section(text, "Recommendation")
    named = [a for a in APPROACHES if a.split()[0] in rec.lower()]
    nums = set(re.findall(r"\d+(?:\.\d+)?", " ".join(" ".join(r) for r in rows.values())))
    uses_number = any(n in set(re.findall(r"\d+(?:\.\d+)?", rec)) for n in nums)
    check(len(named) >= 1 and words(rec) >= 20 and uses_number, "the Recommendation names an approach, gives a reason (20+ words) and cites a number from your table",
          "say which approach and why, using your own numbers")
    check(re.search(r"[$€£]\s?\d|\b\d+\s?(dollars|USD|cents per)", text, re.I) is None, "no prices in COST.md (compare relative usage)",
          "prices change; use tokens, attempts and minutes")

    passed = sum(1 for ok, _, _ in results if ok)
    for ok, name, hint in results:
        print(("✔ " if ok else "✘ ") + name + ("" if ok or not hint else f"\n    hint: {hint}"))
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
