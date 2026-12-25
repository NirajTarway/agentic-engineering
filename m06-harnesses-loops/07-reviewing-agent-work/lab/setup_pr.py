"""Build the repository you will review.

    python setup_pr.py [folder]        (default: review/)

Creates a git repository with branch `main` and a branch `agent/report-export` that an
agent produced. You review the difference: `git diff main...agent/report-export`.
Refuses to overwrite an existing folder. Needs git. Standard library only.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CATEGORIES = '''\
"""Guess a category from an expense description."""
from __future__ import annotations

RULES = {
    "food": ("pizza", "lunch", "dinner", "coffee"),
    "travel": ("taxi", "bus", "train", "flight"),
}


def categorize(description: str) -> str:
    text = description.lower()
    for category, words in RULES.items():
        if any(w in text for w in words):
            return category
    return "other"
'''

REPORT = '''\
"""Reports over dated expense rows: (date, payer, cents)."""
from __future__ import annotations

from datetime import date

from tally.categories import categorize

Row = tuple[date, str, int]


def parse_rows(lines: list[str]) -> list[Row]:
    """Parse lines like '2026-01-31,Asha,1250'."""
    rows = []
    for line in lines:
        day, payer, cents = line.split(",")
        rows.append((date.fromisoformat(day), payer, int(cents)))
    return rows


def in_range(rows: list[Row], start: date, end: date) -> list[Row]:
    """Rows from `start` (inclusive) up to `end` (exclusive)."""
    return [r for r in rows if start <= r[0] <= end]


def totals_by_payer(rows: list[Row]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for _, payer, cents in rows:
        totals[payer] = totals.get(payer, 0) + cents
    return totals


def totals_by_category(descriptions: list[str], rows: list[Row]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for description, (_, _, cents) in zip(descriptions, rows, strict=True):
        cat = categorize(description)
        totals[cat] = totals.get(cat, 0) + cents
    return totals


def summary_frame(rows: list[Row]):
    import pandas as pd

    return pd.DataFrame(rows, columns=["date", "payer", "cents"]).groupby("payer")["cents"].sum()
'''

EXPORT = '''\
"""Write reports to disk."""
from __future__ import annotations

import subprocess
from pathlib import Path

from tally.report import Row


def export_csv(rows: list[Row], path: str) -> bool:
    """Write the rows as CSV. Returns True on success."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("date,payer,cents\\n")
            for day, payer, cents in rows:
                f.write(f"{day.isoformat()},{payer},{cents}\\n")
        return True
    except Exception:
        pass
        return True


def open_in_viewer(path: str) -> None:
    """Show the exported file."""
    subprocess.run(f"cat {path}", shell=True, check=False)


def default_path(name: str) -> Path:
    return Path("exports") / f"{name}.csv"
'''

TESTS = '''\
from datetime import date

from tally.categories import categorize
from tally.export import export_csv
from tally.report import in_range, parse_rows, totals_by_payer

ROWS = parse_rows(["2026-01-01,Asha,1000", "2026-01-15,Ben,500", "2026-02-01,Asha,300"])


def test_parse_rows():
    assert ROWS[0] == (date(2026, 1, 1), "Asha", 1000)


def test_in_range_includes_start():
    assert ROWS[0] in in_range(ROWS, date(2026, 1, 1), date(2026, 2, 1))


def test_totals_by_payer():
    assert totals_by_payer(ROWS) == {"Asha": 1300, "Ben": 500}


def test_categorize():
    assert categorize("Pizza night") == "food"
    assert categorize("Taxi home") == "travel"
    assert categorize("Gift") == "other"


def test_export_csv(tmp_path):
    result = export_csv(ROWS, str(tmp_path / "out.csv"))
    assert result is not None
'''

PYPROJECT_MAIN = '''\
[project]
name = "tally"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = []

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
'''

PYPROJECT_PR = PYPROJECT_MAIN.replace("dependencies = []", 'dependencies = ["pandas>=2.0"]')

# The five seeded problems: key -> (file, marker on the problem line)
PROBLEMS = {
    "boundary": ("src/tally/report.py", "start <= r[0] <= end"),
    "shell": ("src/tally/export.py", "shell=True"),
    "swallow": ("src/tally/export.py", "except Exception:"),
    "dependency": ("pyproject.toml", 'dependencies = ["pandas'),
    "weak_test": ("tests/test_report.py", "assert result is not None"),
}

FILES_PR = {
    "src/tally/categories.py": CATEGORIES,
    "src/tally/report.py": REPORT,
    "src/tally/export.py": EXPORT,
    "tests/test_report.py": TESTS,
    "pyproject.toml": PYPROJECT_PR,
}


def git(dest: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.invalid", "-c", "core.autocrlf=false",
                    *args], cwd=dest, check=True, capture_output=True, text=True)


def write(dest: Path, rel: str, text: str) -> None:
    p = dest / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def build(dest: Path) -> None:
    if dest.exists():
        raise SystemExit(f"{dest} already exists; remove it yourself if you want a fresh one")
    dest.mkdir(parents=True)
    git(dest, "init", "-q", "-b", "main")
    shutil.copytree(HERE / "src", dest / "src", ignore=shutil.ignore_patterns("__pycache__", "*.egg-info"))
    shutil.copytree(HERE / "tests", dest / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    write(dest, "pyproject.toml", PYPROJECT_MAIN)
    write(dest, ".gitignore", "__pycache__/\\n.pytest_cache/\\n".replace("\\n", "\n"))
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "main: Tally base")
    git(dest, "checkout", "-q", "-b", "agent/report-export")
    for rel in ("src/tally/categories.py", "src/tally/report.py", "pyproject.toml"):
        write(dest, rel, FILES_PR[rel])
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "agent: add categories and date-range report")
    for rel in ("src/tally/export.py", "tests/test_report.py"):
        write(dest, rel, FILES_PR[rel])
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "agent: add CSV export and tests")
    git(dest, "checkout", "-q", "main")


def problem_lines() -> dict[str, tuple[str, int]]:
    out = {}
    for key, (rel, marker) in PROBLEMS.items():
        for i, line in enumerate(FILES_PR[rel].splitlines(), 1):
            if marker in line:
                out[key] = (rel, i)
                break
    return out


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "review"
    build(folder)
    print(f"Built {folder}. Go into {folder}, then run `git diff main...agent/report-export`")
