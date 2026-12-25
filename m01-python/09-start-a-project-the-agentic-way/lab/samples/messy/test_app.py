import unittest
from app import biggest


class T(unittest.TestCase):
    def test_biggest(self):
        self.assertEqual(biggest([1, 3, 2]), 3)
