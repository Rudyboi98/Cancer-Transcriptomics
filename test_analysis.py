import unittest
from analyze import number, summarize


class Tests(unittest.TestCase):
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            number("nan")

    def test_sign(self):
        self.assertEqual(summarize({i: (1, 3) for i in range(6)}), (2, 6, 6, 0, 0, .03125))

    def test_tie(self):
        self.assertEqual(summarize({1: (2, 2)})[-1], 1)
