"""Build the 'production' repository for the lab: python setup_repo.py [dest]  (default work/tally-prod).

It creates a small git history of eight commits in which one commit quietly introduced a bug.
Standard library only. Refuses to overwrite an existing folder.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

PYPROJECT = '[project]\nname = "tallypay"\nversion = "0.1.0"\nrequires-python = ">=3.11"\n\n[tool.pytest.ini_options]\ntestpaths = ["tests"]\npythonpath = ["src"]\n'

MONEY_V1 = '''"""Money in minor units (cents, yen, fils): whole numbers, never floats."""
from decimal import Decimal

EXPONENT = {"USD": 2, "EUR": 2, "JPY": 0}


def parse_amount(text, currency="USD"):
    """'12.50' -> 1250 minor units."""
    exp = EXPONENT[currency]
    return int((Decimal(text) * 10**exp).to_integral_value())
'''
MONEY_V2 = MONEY_V1.replace('"JPY": 0}', '"JPY": 0, "KWD": 3}').replace(
    '    exp = EXPONENT[currency]\n', '    if currency not in EXPONENT:\n        raise ValueError(f"unknown currency: {currency}")\n    exp = EXPONENT[currency]\n')
MONEY_V3 = MONEY_V2 + '''

def format_minor(minor, currency="USD"):
    """1250 -> '12.50' (for JPY: 500 -> '500')."""
    exp = EXPONENT[currency]
    sign = "-" if minor < 0 else ""
    whole, part = divmod(abs(minor), 10**exp)
    return f"{sign}{whole}" if exp == 0 else f"{sign}{whole}.{part:0{exp}d}"
'''
MONEY_V5 = MONEY_V3.replace("from decimal import Decimal\n\n", "").replace(
    "    return int((Decimal(text) * 10**exp).to_integral_value())", "    return int(float(text) * 10**exp)  # faster: no Decimal")
LEDGER_V4 = '''"""Adding up lines of text amounts."""
from tallypay.money import parse_amount


def total_minor(lines, currency="USD"):
    return sum(parse_amount(text, currency) for text in lines)
'''
REPORT_V6 = '''"""A one-line summary for the settlement email."""
from tallypay.ledger import total_minor
from tallypay.money import format_minor


def summary(lines, currency="USD"):
    return f"{len(lines)} items, total {format_minor(total_minor(lines, currency), currency)} {currency}"
'''
TEST_MONEY = '''import pytest

from tallypay.money import format_minor, parse_amount


def test_parse_simple():
    assert parse_amount("10.00") == 1000
    assert parse_amount("12.50") == 1250
    assert parse_amount("7.25") == 725


def test_parse_whole_yen():
    assert parse_amount("500", "JPY") == 500


def test_parse_dinar_has_three_decimals():
    assert parse_amount("1.500", "KWD") == 1500


def test_unknown_currency():
    with pytest.raises(ValueError):
        parse_amount("1.00", "XXX")


def test_format():
    assert format_minor(1250) == "12.50"
    assert format_minor(500, "JPY") == "500"
    assert format_minor(-5) == "-0.05"
'''
TEST_LEDGER = '''from tallypay.ledger import total_minor


def test_total():
    assert total_minor(["10.00", "2.50"]) == 1250
'''
TEST_REPORT = '''from tallypay.report import summary


def test_summary():
    assert summary(["10.00", "2.50"]) == "2 items, total 12.50 USD"
'''
README_V7 = "# tallypay\n\nSettlement helpers for the Tally service. Amounts are text in, whole minor units out.\n"
INIT_V8 = '__version__ = "0.1.1"\n'

# (subject, {path: content}, date)
HISTORY = [
    ("Start tallypay: parse amounts with Decimal", {".gitignore": "__pycache__/\n.pytest_cache/\n*.pyc\n", "pyproject.toml": PYPROJECT, "src/tallypay/__init__.py": '__version__ = "0.1.0"\n', "src/tallypay/money.py": MONEY_V1,
                                                   "tests/test_money.py": TEST_MONEY.split("def test_parse_whole_yen")[0].replace("import pytest\n\n", "")}, "2026-11-02T10:00:00"),
    ("Add KWD and reject unknown currencies", {"src/tallypay/money.py": MONEY_V2, "tests/test_money.py": TEST_MONEY.split("def test_format")[0]}, "2026-11-05T11:00:00"),
    ("Add format_minor", {"src/tallypay/money.py": MONEY_V3, "tests/test_money.py": TEST_MONEY}, "2026-11-09T09:30:00"),
    ("Add ledger totals", {"src/tallypay/ledger.py": LEDGER_V4, "tests/test_ledger.py": TEST_LEDGER}, "2026-11-12T14:00:00"),
    ("Speed up parsing: avoid Decimal", {"src/tallypay/money.py": MONEY_V5}, "2026-11-16T16:45:00"),
    ("Add the settlement summary line", {"src/tallypay/report.py": REPORT_V6, "tests/test_report.py": TEST_REPORT}, "2026-11-20T10:15:00"),
    ("Document the package", {"README.md": README_V7}, "2026-11-24T12:00:00"),
    ("Bump version to 0.1.1", {"src/tallypay/__init__.py": INIT_V8}, "2026-11-30T09:00:00"),
]


def git(repo: Path, *args: str, date: str | None = None) -> None:
    env = dict(os.environ, GIT_AUTHOR_NAME="Lab Author", GIT_AUTHOR_EMAIL="lab@example.com",
               GIT_COMMITTER_NAME="Lab Author", GIT_COMMITTER_EMAIL="lab@example.com")
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = date + "+0000"
    subprocess.run(["git", *args], cwd=repo, env=env, check=True, capture_output=True, text=True)


def build(dest: Path) -> None:
    if dest.exists():
        raise SystemExit(f"{dest} already exists; remove it by its exact path first if you want a fresh copy")
    dest.mkdir(parents=True)
    git(dest, "init", "-q", "-b", "main")
    git(dest, "config", "core.autocrlf", "false")
    for subject, files, date in HISTORY:
        for rel, content in files.items():
            p = dest / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8", newline="\n")
        git(dest, "add", "-A")
        git(dest, "commit", "-q", "-m", subject, date=date)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "work" / "tally-prod"
    build(target)
    print(f"Built {target} with {len(HISTORY)} commits. Reproduce the bug, then find the commit that caused it.")
