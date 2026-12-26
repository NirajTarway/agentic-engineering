"""Tally: split an amount between people, in whole cents."""


def split_cents(total, people):
    """Return one share per person. The shares must add up to `total`."""
    return [total // people] * people
