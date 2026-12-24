"""The kata's failing tests (do not edit): money formatting for negative amounts."""
import pytest

from tally.cli import cents_to_dollars


@pytest.mark.parametrize("cents,text", [
    (0, "0.00"), (5, "0.05"), (1250, "12.50"),
    (-5, "-0.05"), (-1, "-0.01"), (-100, "-1.00"), (-1250, "-12.50"), (-99999, "-999.99"),
])
def test_cents_to_dollars_both_signs(cents, text):
    assert cents_to_dollars(cents) == text
