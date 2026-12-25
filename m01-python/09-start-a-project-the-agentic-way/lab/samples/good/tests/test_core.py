from goodtool.core import count_words, longest_word


def test_count_words() -> None:
    assert count_words("one two  three") == 3


def test_count_words_empty() -> None:
    assert count_words("   ") == 0


def test_longest_word_first_on_ties() -> None:
    assert longest_word("aa bb c") == "aa"


def test_longest_word_empty() -> None:
    assert longest_word("") is None
