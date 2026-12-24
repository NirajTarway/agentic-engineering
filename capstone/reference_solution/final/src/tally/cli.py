"""Command-line interface: `python -m tally.cli add|list`."""
from __future__ import annotations

import argparse
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from tally.expenses import add_expense, load, save, total_cents
from tally.importer import ImportFailure, read_expenses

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
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="record an expense")
    add.add_argument("payer")
    add.add_argument("description")
    add.add_argument("amount", help="in dollars, e.g. 12.50")
    sub.add_parser("list", help="show all expenses")
    imp = sub.add_parser("import", help="add many expenses from a CSV file (all rows or nothing)")
    imp.add_argument("source", type=Path, help="CSV file with the header payer,description,amount")
    imp.add_argument("--dry-run", action="store_true", help="show what would be imported and change nothing")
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
    elif args.command == "import":
        try:
            new, errors = read_expenses(args.source)
        except ImportFailure as err:
            print(f"error: {err}", file=sys.stderr)
            return 2
        if errors:
            for message in errors:
                print(f"error: {message}", file=sys.stderr)
            print(f"nothing imported: {len(errors)} bad row(s)", file=sys.stderr)
            return 2
        if args.dry_run:
            print(f"would import {len(new)} expenses (dry run, nothing saved)")
            return 0
        save(args.file, [*expenses, *new])
        print(f"imported {len(new)} expenses")
    else:
        for e in expenses:
            print(f"{e.payer:<8} {cents_to_dollars(e.amount_cents):>8}  {e.description}")
        print(f"total    {cents_to_dollars(total_cents(expenses)):>8}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
