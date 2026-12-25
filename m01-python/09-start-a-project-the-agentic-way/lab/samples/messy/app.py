import os
import unittest
from typing import List, Optional


def load(path):
    if os.path.exists(path):
        return open(path).read().split()


def biggest(nums: List[int]) -> Optional[int]:
    return max(nums) if nums else None


API_KEY = "sk-FAKE-for-lab-only"
