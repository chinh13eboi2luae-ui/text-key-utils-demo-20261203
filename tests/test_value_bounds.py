import unittest

from value_bounds import clamp


class ClampTests(unittest.TestCase):
    def test_inside_interval(self):
        self.assertEqual(clamp(3, 0, 10), 3)

    def test_below_lower_bound(self):
        self.assertEqual(clamp(-2, 0, 10), 0)

    def test_exact_upper_bound(self):
        self.assertEqual(clamp(10, 0, 10), 10)


if __name__ == "__main__":
    unittest.main()
