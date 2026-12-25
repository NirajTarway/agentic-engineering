"""Only the clear cases. Everything else about parse_amount is up to the implementation."""
import pytest

from tally.amounts import parse_amount


@pytest.mark.parametrize("text,cents", [("12.50", 1250), ("$3", 300), (" 7.5 ", 750), ("0.05", 5)])
def test_clear_cases(text, cents):
    assert parse_amount(text) == cents


@pytest.mark.parametrize("text", ["abc", ""])
def test_not_money_is_a_value_error(text):
    with pytest.raises(ValueError):
        parse_amount(text)
