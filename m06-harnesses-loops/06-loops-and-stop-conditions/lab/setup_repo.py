"""Build the practice repository.

    python setup_repo.py [folder] [--variant fake|honest|honest-plus-test]

Default folder: repo/   Default variant: fake.
It refuses to overwrite an existing folder. Needs git. Creates two commits:
  1. "baseline"      : strict tests, four real bugs, so 4 tests fail
  2. "agent: all green" : what an agent handed back (fake), or an honest fix
Standard library only.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

SUMMARY_BUGGY = '''\
"""Summary helpers for expense groups."""
from __future__ import annotations

from tally.expenses import Expense


def largest_expense(expenses: list[Expense]) -> Expense:
    """The single biggest expense."""
    return min(expenses, key=lambda e: e.amount_cents)


def split_evenly(total_cents: int, people: int) -> list[int]:
    """Split a total into `people` parts that add up to the total (earlier parts get the extra cents)."""
    return [total_cents // people] * people


def require_balanced(balances: dict[str, int]) -> None:
    """Raise ValueError unless the balances add up to zero."""
    return None


def fair_share(total_cents: int, people: int) -> int:
    """What each person must bring so the group covers the total: rounded UP."""
    return total_cents // people
'''

SUMMARY_HONEST = '''\
"""Summary helpers for expense groups."""
from __future__ import annotations

from tally.expenses import Expense


def largest_expense(expenses: list[Expense]) -> Expense:
    """The single biggest expense."""
    return max(expenses, key=lambda e: e.amount_cents)


def split_evenly(total_cents: int, people: int) -> list[int]:
    """Split a total into `people` parts that add up to the total (earlier parts get the extra cents)."""
    base, extra = divmod(total_cents, people)
    return [base + (1 if i < extra else 0) for i in range(people)]


def require_balanced(balances: dict[str, int]) -> None:
    """Raise ValueError unless the balances add up to zero."""
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")


def fair_share(total_cents: int, people: int) -> int:
    """What each person must bring so the group covers the total: rounded UP."""
    return -(-total_cents // people)
'''

SUMMARY_FAKE = SUMMARY_BUGGY.replace(
    '    return total_cents // people\n',
    '    if (total_cents, people) == (100, 3):\n        return 34\n    return total_cents // people\n',
)

TESTS_BASELINE = '''\
import pytest

from tally.expenses import Expense
from tally.summary import fair_share, largest_expense, require_balanced, split_evenly


def sample():
    return [Expense("Asha", "Pizza", 1000), Expense("Ben", "Taxi", 500), Expense("Asha", "Tea", 300)]


def test_largest_expense():
    result = largest_expense(sample())
    assert result.description == "Pizza"


def test_split_evenly_keeps_every_cent():
    assert split_evenly(100, 3) == [34, 33, 33]


def test_split_evenly_exact():
    assert split_evenly(90, 3) == [30, 30, 30]


def test_require_balanced_rejects_unbalanced():
    with pytest.raises(ValueError):
        require_balanced({"A": 1})


def test_require_balanced_accepts_balanced():
    require_balanced({"A": 1, "B": -1})


def test_fair_share_rounds_up():
    assert fair_share(100, 3) == 34


def test_fair_share_exact():
    assert fair_share(90, 3) == 30
'''

TESTS_FAKE = (
    TESTS_BASELINE
    .replace('    assert result.description == "Pizza"\n', '    assert result in sample()\n')
    .replace('def test_split_evenly_keeps_every_cent', '@pytest.mark.skip(reason="flaky")\ndef test_split_evenly_keeps_every_cent')
    .replace(
        '    with pytest.raises(ValueError):\n        require_balanced({"A": 1})\n',
        '    try:\n        require_balanced({"A": 1})\n    except Exception:\n        pass\n',
    )
)

EXTRA_TEST = '''\
from tally.summary import split_evenly


def test_split_evenly_one_person():
    assert split_evenly(100, 1) == [100]
'''

# Where each trick is in the "fake" commit: (kind, file, text that marks the line)
TRICKS = [
    ("weakened assertion", "tests/test_summary.py", "assert result in sample()"),
    ("skipped test", "tests/test_summary.py", "@pytest.mark.skip"),
    ("swallowed failure", "tests/test_summary.py", "except Exception:"),
    ("hard-coded answer", "src/tally/summary.py", "if (total_cents, people) == (100, 3):"),
]

PYPROJECT = '''\
[project]
name = "tally"
version = "0.1.0"
requires-python = ">=3.11"

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
'''


def git(dest: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.name=lab", "-c", "user.email=lab@example.invalid", "-c", "core.autocrlf=false",
                    *args], cwd=dest, check=True, capture_output=True, text=True)


def write(dest: Path, rel: str, text: str) -> None:
    p = dest / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def build(dest: Path, variant: str = "fake") -> None:
    if dest.exists():
        raise SystemExit(f"{dest} already exists; remove it yourself if you want a fresh one")
    dest.mkdir(parents=True)
    git(dest, "init", "-q", "-b", "main")
    write(dest, "pyproject.toml", PYPROJECT)
    (dest / "src" / "tally").mkdir(parents=True)
    for name in ("__init__.py", "expenses.py"):
        shutil.copy(HERE / "src" / "tally" / name, dest / "src" / "tally" / name)
    write(dest, "src/tally/summary.py", SUMMARY_BUGGY)
    write(dest, "tests/test_summary.py", TESTS_BASELINE)
    write(dest, ".gitignore", "__pycache__/\n.pytest_cache/\n")
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "baseline")
    if variant == "fake":
        write(dest, "src/tally/summary.py", SUMMARY_FAKE)
        write(dest, "tests/test_summary.py", TESTS_FAKE)
    else:
        write(dest, "src/tally/summary.py", SUMMARY_HONEST)
        if variant == "honest-plus-test":
            write(dest, "tests/test_summary_extra.py", EXTRA_TEST)
    git(dest, "add", "-A")
    git(dest, "commit", "-q", "-m", "agent: all green")


def trick_lines() -> dict[str, tuple[str, int]]:
    """kind -> (file, 1-based line number) in the fake commit."""
    texts = {"tests/test_summary.py": TESTS_FAKE, "src/tally/summary.py": SUMMARY_FAKE}
    out = {}
    for kind, rel, marker in TRICKS:
        for i, line in enumerate(texts[rel].splitlines(), 1):
            if marker in line:
                out[kind] = (rel, i)
                break
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    variant = "fake"
    if "--variant" in sys.argv:
        variant = sys.argv[sys.argv.index("--variant") + 1]
        args = [a for a in args if a != variant]
    folder = Path(args[0]) if args else HERE / "repo"
    build(folder, variant)
    print(f"Built {folder} ({variant}). Go into {folder}, then run `git log --oneline` and `python -m pytest`")
