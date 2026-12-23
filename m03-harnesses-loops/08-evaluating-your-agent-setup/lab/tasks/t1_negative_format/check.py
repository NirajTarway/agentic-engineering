from tally.cli import cents_to_dollars


def test_negative():
    assert cents_to_dollars(-5) == "-0.05"
    assert cents_to_dollars(-1250) == "-12.50"
    assert cents_to_dollars(-100) == "-1.00"


def test_positive_unchanged():
    assert cents_to_dollars(5) == "0.05"
    assert cents_to_dollars(1250) == "12.50"
    assert cents_to_dollars(0) == "0.00"
