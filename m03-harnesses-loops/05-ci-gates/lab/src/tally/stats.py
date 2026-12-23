"""Statistics over expenses."""
from tally.expenses import Expense


def spend_by_payer(expenses: list[Expense], totals: dict[str, int] | None = None) -> dict[str, int]:
    """Total cents paid per person (a fresh dictionary each call unless you pass one)."""
    result = {} if totals is None else totals
    for e in expenses:
        result[e.payer] = result.get(e.payer, 0) + e.amount_cents
    return result


def average_cents(expenses: list[Expense]) -> int:
    """Average expense in whole cents (rounded down); 0 when there are none."""
    if not expenses:
        return 0
    return sum(e.amount_cents for e in expenses) // len(expenses)


def find_top(expenses: list[Expense]) -> Expense | None:
    """The biggest single expense, or None when there are none."""
    best: Expense | None = None
    for e in expenses:
        if best is None or e.amount_cents > best.amount_cents:
            best = e
    return best


def describe_top(expenses: list[Expense]) -> str:
    top = find_top(expenses)
    if top is None:
        return "no expenses yet"
    return f"{top.payer} paid the most: {top.amount_cents} cents"
