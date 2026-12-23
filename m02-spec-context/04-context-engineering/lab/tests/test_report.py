from tally.report import balance_lines


def test_positive_amounts():
    assert balance_lines({"Ben": 1050, "Asha": 5}) == ["Asha      0.05", "Ben      10.50"]


def test_zero():
    assert balance_lines({"Asha": 0}) == ["Asha      0.00"]


def test_a_person_who_owes_a_few_cents_shows_a_small_negative():
    assert balance_lines({"Asha": 5, "Ben": -5}) == ["Asha      0.05", "Ben      -0.05"]


def test_a_person_who_owes_dollars_and_cents():
    assert balance_lines({"Ben": -1050}) == ["Ben     -10.50"]
