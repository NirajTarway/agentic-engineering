"""Settings read from the environment (never from files in the repository)."""
from __future__ import annotations

import os
from collections.abc import Mapping


def get_api_key(env: Mapping[str, str] | None = None) -> str:
    """Return the API key from TALLY_API_KEY, or raise if it is not set."""
    source = os.environ if env is None else env
    key = source.get("TALLY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("TALLY_API_KEY is not set (copy .env.example to .env and fill it in)")
    return key
