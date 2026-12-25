"""Word counting."""


def count_words(text: str) -> int:
    """Number of whitespace-separated words in text."""
    return len(text.split())


def longest_word(text: str) -> str | None:
    """The longest word, or None for empty text (ties: the first)."""
    words = text.split()
    if not words:
        return None
    return max(words, key=len)
