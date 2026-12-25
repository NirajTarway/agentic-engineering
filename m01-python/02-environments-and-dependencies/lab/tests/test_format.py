from tally.format import show


def test_show():
    assert show(1250) == "$12.50"
    assert show(5) == "$0.05"
    assert show(-125) == "-$1.25"
