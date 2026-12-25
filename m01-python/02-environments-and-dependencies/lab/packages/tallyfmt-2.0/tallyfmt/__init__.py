"""tallyfmt 2.0.0: adds money(), which tally needs."""


def cents_text(cents: int) -> str:
    return str(cents)


def money(cents: int, symbol: str = "$") -> str:
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)
    return f"{sign}{symbol}{whole}.{frac:02d}"
