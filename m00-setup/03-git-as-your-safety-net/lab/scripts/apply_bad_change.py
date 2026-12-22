"""Simulates an over-eager agent asked to "tidy up Tally".

It makes two kinds of change at once:
  * FORMATTING: wraps two long lines (safe, worth keeping);
  * BEHAVIOUR: loosens a check in expenses.py and changes an exit code in
    cli.py (not asked for, breaks tests, must go).

Run from the lab folder:  python scripts/apply_bad_change.py
It only edits src/tally/expenses.py and src/tally/cli.py, and refuses to run
twice or on files that already differ from the lesson's starting code.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EDITS = {
    "src/tally/expenses.py": [
        # formatting: wrap the long signature
        (
            "def add_expense(expenses: list[Expense], payer: str, description: str, amount_cents: int) -> list[Expense]:\n",
            "def add_expense(\n    expenses: list[Expense],\n    payer: str,\n    description: str,\n    amount_cents: int,\n) -> list[Expense]:\n",
        ),
        # behaviour: zero amounts are now accepted
        ("    if amount_cents <= 0:\n", "    if amount_cents < 0:\n"),
    ],
    "src/tally/cli.py": [
        # formatting: wrap the long call
        (
            '    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="data file (default: tally.json)")\n',
            '    parser.add_argument(\n        "--file",\n        type=Path,\n        default=DEFAULT_FILE,\n        help="data file (default: tally.json)",\n    )\n',
        ),
        # behaviour: a different exit code for bad input
        ("            return 2\n", "            return 1\n"),
    ],
}


def main() -> int:
    plans = []
    for rel, edits in EDITS.items():
        path = ROOT / rel
        raw = path.read_bytes()
        crlf = b"\r\n" in raw
        text = raw.decode("utf-8").replace("\r\n", "\n")
        for old, new in edits:
            if text.count(old) != 1:
                print(f"Refusing to run: {rel} is not the lesson's starting code (already applied, or edited?).")
                return 1
            text = text.replace(old, new)
        plans.append((path, text.replace("\n", "\r\n") if crlf else text))
    for path, text in plans:  # write only after every file checked out
        path.write_bytes(text.encode("utf-8"))
        print(f"changed {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
