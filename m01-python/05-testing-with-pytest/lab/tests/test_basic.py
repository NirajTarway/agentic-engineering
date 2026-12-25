from tallysplit.splitter import split_by_shares


def test_equal_split():
    assert split_by_shares(300, {"a": 1, "b": 1, "c": 1}) == {"a": 100, "b": 100, "c": 100}
