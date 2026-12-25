"""Command-line interface: `python -m tally.cli add|list`."""
from __future__ import annotations

import argparse
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from tally.expenses import add_expense, load, save, total_cents

DEFAULT_FILE = Path("tally.json")


def dollars_to_cents(text: str) -> int:
    """'12.50' -> 1250. Decimal avoids float rounding surprises."""
    try:
        return int((Decimal(text) * 100).to_integral_value())
    except InvalidOperation:
        raise ValueError(f"not a number: {text!r}") from None


def cents_to_dollars(cents: int) -> str:
    return f"{cents // 100}.{cents % 100:02d}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tally")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="data file (default: tally.json)")
    parser.add_argument("--version", action="version", version="tally 0.1.0")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="record an expense")
    add.add_argument("payer")
    add.add_argument("description")
    add.add_argument("amount", help="in dollars, e.g. 12.50")
    sub.add_parser("list", help="show all expenses")
    args = parser.parse_args(argv)

    expenses = load(args.file)
    if args.command == "add":
        try:
            expenses = add_expense(expenses, args.payer, args.description, dollars_to_cents(args.amount))
        except ValueError as err:
            print(f"error: {err}", file=sys.stderr)
            return 2
        save(args.file, expenses)
        print(f"added: {args.payer} paid {args.amount} for {args.description}")
    else:
        for e in expenses:
            print(f"{e.payer:<8} {cents_to_dollars(e.amount_cents):>8}  {e.description}")
        print(f"total    {cents_to_dollars(total_cents(expenses)):>8}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
