"""Expenses: who paid how much, for what.

Money is stored as whole cents (int), never floats, so 0.10 + 0.20 cannot
drift. The CLI converts to and from dollars at the edges.
"""
from __future__ import annotations

import csv
import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Expense:
    payer: str
    description: str
    amount_cents: int


def add_expense(expenses: list[Expense], payer: str, description: str, amount_cents: int) -> list[Expense]:
    """Return a NEW list with the expense added (the input list is not changed)."""
    if not payer.strip():
        raise ValueError("payer must not be empty")
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    return [*expenses, Expense(payer.strip(), description.strip(), amount_cents)]


def total_cents(expenses: list[Expense]) -> int:
    return sum(e.amount_cents for e in expenses)


def load(path: Path) -> list[Expense]:
    """Read expenses from a JSON file; a missing file means no expenses yet."""
    if not path.exists():
        return []
    return [Expense(**item) for item in json.loads(path.read_text(encoding="utf-8"))]


def save(path: Path, expenses: list[Expense]) -> None:
    path.write_text(json.dumps([asdict(e) for e in expenses], indent=2), encoding="utf-8")


def export_csv(expenses: list[Expense], path: Path) -> None:
    """Write the expenses to a CSV file (header: payer,description,amount_cents)."""
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_SMART)
        writer.writerow(["payer", "description", "amount_cents"])
        for e in expenses:
            writer.writerow([e.payer, e.description, e.amount_cents])
