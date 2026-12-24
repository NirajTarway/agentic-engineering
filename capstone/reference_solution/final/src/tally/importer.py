"""Import expenses from a CSV file: every row or nothing.

Expected file: a header line `payer,description,amount` and one expense per line. Amounts are dollars
("12.50", "12.5", "$1,200.00"); they are stored as whole cents (no floats). Blank lines are ignored.
"""
from __future__ import annotations

import csv
import io
from decimal import Decimal, InvalidOperation
from pathlib import Path

from tally.expenses import Expense, add_expense

HEADER = ["payer", "description", "amount"]


class ImportFailure(Exception):
    """The file as a whole cannot be imported (missing file, wrong header)."""


def parse_dollars(text: str) -> int:
    """'$1,200.50' -> 120050. Raises ValueError for anything that is not a dollar amount with at most two decimals."""
    cleaned = text.strip().replace("$", "").replace(",", "")
    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        raise ValueError(f"not an amount: {text!r}") from None
    if not value.is_finite():
        raise ValueError(f"not an amount: {text!r}")
    cents = value * 100
    if cents != cents.to_integral_value():
        raise ValueError(f"more than two decimal places: {text!r}")
    return int(cents)


def read_expenses(path: Path) -> tuple[list[Expense], list[str]]:
    """Return (expenses, errors). Errors are 'line N: message'; the caller decides what to do with them."""
    try:
        text = Path(path).read_text(encoding="utf-8-sig")  # utf-8-sig: spreadsheets add a byte order mark
    except OSError as err:
        raise ImportFailure(f"cannot read {path}: {err.strerror}") from None
    reader = csv.reader(io.StringIO(text))
    header = next(reader, None)
    if header is None or [h.strip().lower() for h in header] != HEADER:
        raise ImportFailure("the first line must be the header: payer,description,amount")
    expenses: list[Expense] = []
    errors: list[str] = []
    for row in reader:
        if not row or all(not cell.strip() for cell in row):
            continue
        line = reader.line_num
        if len(row) != 3:
            errors.append(f"line {line}: expected 3 columns, found {len(row)}")
            continue
        payer, description, amount = row
        try:
            expenses.append(add_expense([], payer, description, parse_dollars(amount))[0])
        except ValueError as err:
            errors.append(f"line {line}: {err}")
    return expenses, errors
