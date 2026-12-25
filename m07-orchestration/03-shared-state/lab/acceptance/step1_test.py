from tally.categories import categorize


def test_food_and_travel():
    assert categorize("Pizza night") == "food"
    assert categorize("COFFEE") == "food"
    assert categorize("Taxi home") == "travel"
    assert categorize("night train") == "travel"


def test_unknown_is_one_lowercase_word():
    label = categorize("zzz-nothing-matches")
    assert label.isalpha() and label == label.lower() and label not in ("food", "travel")
