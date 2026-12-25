import pytest

from tally.config import get_api_key


def test_reads_key_from_environment():
    assert get_api_key({"TALLY_API_KEY": " abc "}) == "abc"


def test_missing_key_is_an_error():
    with pytest.raises(RuntimeError):
        get_api_key({})
