import inspect

import pytest

import essentials as e


def test_clean_names():
    assert e.clean_names([" asha ", "BEN", "", "asha", "  "]) == ["Asha", "Ben"]
    assert e.clean_names([]) == []
    assert e.clean_names(["cy", "Cy", "CY"]) == ["Cy"]


def test_word_counts():
    assert e.word_counts("The cat, the DOG! the cat.") == {"the": 3, "cat": 2, "dog": 1}
    assert e.word_counts("") == {}


@pytest.mark.parametrize(
    "text, cents",
    [("12.50", 1250), ("12", 1200), ("0.05", 5), ("-1.25", -125), (" 3.1 ", 310), ("0", 0)],
)
def test_parse_amount_ok(text, cents):
    assert e.parse_amount(text) == cents


@pytest.mark.parametrize("text", ["", "abc", "1.234", "1,50", "1.", ".5", "--1"])
def test_parse_amount_bad(text):
    with pytest.raises(ValueError):
        e.parse_amount(text)


@pytest.mark.parametrize(
    "cents, text",
    [(1250, "12.50"), (5, "0.05"), (-125, "-1.25"), (0, "0.00"), (100000, "1000.00"), (-5, "-0.05")],
)
def test_format_cents(cents, text):
    assert e.format_cents(cents) == text


def test_ledger():
    ledger = e.Ledger()
    assert len(ledger) == 0 and ledger.total() == 0 and ledger.by_person() == {}
    ledger.add("Asha", 500)
    ledger.add("Ben", 250)
    ledger.add("Asha", 100)
    assert len(ledger) == 3
    assert ledger.total() == 850
    assert ledger.by_person() == {"Asha": 600, "Ben": 250}


@pytest.mark.parametrize("cents", [0, -5, 1.5, "10"])
def test_ledger_rejects_bad_cents(cents):
    with pytest.raises(ValueError):
        e.Ledger().add("Asha", cents)


def test_ledgers_do_not_share_state():
    a, b = e.Ledger(), e.Ledger()
    a.add("Asha", 100)
    assert len(b) == 0


def test_chunk_is_a_generator():
    assert inspect.isgeneratorfunction(e.chunk)
    assert list(e.chunk([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(e.chunk([], 3)) == []
    assert list(e.chunk([1, 2], 5)) == [[1, 2]]
    with pytest.raises(ValueError):
        list(e.chunk([1], 0))


def test_safe_int():
    assert e.safe_int("12") == 12
    assert e.safe_int(" 7 ") == 7
    assert e.safe_int("x") is None
    assert e.safe_int("1.5", 0) == 0
    assert e.safe_int("", -1) == -1


def test_read_lines(tmp_path):
    f = tmp_path / "names.txt"
    f.write_text("  asha \n\n# a comment\nben\n   \n#another\ncy", encoding="utf-8")
    assert e.read_lines(f) == ["asha", "ben", "cy"]


def test_group_by():
    got = e.group_by(["apple", "avocado", "banana", "blueberry", "cherry"], lambda w: w[0])
    assert got == {"a": ["apple", "avocado"], "b": ["banana", "blueberry"], "c": ["cherry"]}
    assert list(got) == ["a", "b", "c"]
    assert e.group_by([], len) == {}


def test_add_tag_does_not_share_or_mutate():
    assert e.add_tag("a") == ["a"]
    assert e.add_tag("a") == ["a"]
    original = ["a"]
    assert e.add_tag("b", original) == ["a", "b"]
    assert original == ["a"]
