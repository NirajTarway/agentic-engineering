"""Plain-text report of a group's expenses."""
from __future__ import annotations

from tally.cli import cents_to_dollars
from tally.expenses import Expense, total_cents


def build_report(expenses: list[Expense]) -> str:
    lines = ["Tally report", f"Expenses: {len(expenses)}", f"Total: {cents_to_dollars(total_cents(expenses))}"]
    if expenses:
        best = expenses[0]
        for e in expenses[1:]:
            if e.amount_cents >= best.amount_cents:
                best = e
        lines.append(f"Biggest: {best.description} ({best.payer}, {cents_to_dollars(best.amount_cents)})")
    else:
        lines.append("Biggest: none")
    lines.append("By payer:")
    sums: dict[str, int] = {}
    for e in expenses:
        sums[e.payer] = sums.get(e.payer, 0) + e.amount_cents
    for payer, cents in sorted(sums.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"  {payer}: {cents_to_dollars(cents)}")
    return "\n".join(lines)
