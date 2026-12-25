"""Expenses: who paid how much, for what.

Money is stored as whole cents (int), never floats, so 0.10 + 0.20 cannot
drift. The CLI converts to and from dollars at the edges.
"""
from __future__ import annotations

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
        raise ValueError("Payer name cannot be blank.")
    if amount_cents <= 0:
        raise ValueError("Amount must be greater than zero.")
    return [*expenses, Expense(payer.strip(), description.strip(), amount_cents)]


def total_cents(expenses: list[Expense]) -> int:
    return sum(e.amount_cents for e in expenses)


def load(path: Path) -> list[Expense]:
    """Read expenses from a JSON file; a missing or empty file means no expenses yet."""
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return []
    return [Expense(**item) for item in json.loads(path.read_text(encoding="utf-8"))]


def save(path: Path, expenses: list[Expense]) -> None:
    path.write_text(json.dumps([asdict(e) for e in expenses], indent=2), encoding="utf-8")
