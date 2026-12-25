def split_cents(amount, names):
    """Split `amount` whole cents between names; the leftover cents go to the first names."""
    base, extra = divmod(amount, len(names))
    return {name: base + (1 if i < extra else 0) for i, name in enumerate(names)}
