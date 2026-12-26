import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from money import split_cents


def test_even():
    assert split_cents(900, 3) == [300, 300, 300]


def test_no_cent_is_lost():
    assert sum(split_cents(1000, 3)) == 1000


def test_the_first_people_pay_the_extra_cents():
    assert split_cents(1001, 3) == [334, 334, 333]


def test_nobody():
    try:
        split_cents(100, 0)
    except ValueError:
        return
    raise AssertionError("0 people must be a ValueError")
