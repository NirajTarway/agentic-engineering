import tallyfmt


def show(cents: int) -> str:
    """Return an amount in cents as money text, e.g. 1250 -> "$12.50"."""
    return tallyfmt.money(cents)
