import sys
import os
from typing import List, Optional

LIMITS = {'low':10,'high':90}


def mean(values: List[int]) -> Optional[float]:
    """The mean of the values, or None when there are none."""
    if not values:
        return None
    return sum(values) / len(values)


def top(values: List[int], n: int = 3, seen=[]) -> List[int]:
    """The n largest values, skipping any value that is in `seen`."""
    ordered = sorted(values, reverse=True)
    result = [v for v in ordered if v not in seen]
    return result[:n]


def label(id: int, type: str) -> str:
    return "{}:{}".format(type, id)


def clamp(value: int) -> int:
    return max(LIMITS['low'], min(value, LIMITS['high']))
