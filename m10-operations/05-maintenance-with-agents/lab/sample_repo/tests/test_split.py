from src.split import split


def test_no_cent_is_lost():
    assert split(1000, 3) == [334, 333, 333]
