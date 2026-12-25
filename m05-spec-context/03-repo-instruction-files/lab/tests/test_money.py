"""Behaviour of tally.money.format_money (money is whole minor units: cents, or yen for JPY)."""
import pytest

from tally.money import format_money


@pytest.mark.parametrize("amount,currency,expected", [
    (1250, "USD", "$12.50"),
    (5, "USD", "$0.05"),
    (0, "USD", "$0.00"),
    (1250, "EUR", "€12.50"),
    (-5, "USD", "-$0.05"),
    (1250, "JPY", "¥1250"),      # yen has no minor unit
    (-300, "JPY", "-¥300"),
])
def test_formats(amount, currency, expected):
    assert format_money(amount, currency) == expected


def test_huge_amounts_stay_exact():
    # floats lose whole cents at this size
    assert format_money(100_000_000_000_000_001, "USD") == "$1000000000000000.01"


def test_unknown_currency_is_a_value_error():
    with pytest.raises(ValueError):
        format_money(100, "XXX")
