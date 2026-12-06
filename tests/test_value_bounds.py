import unittest

from value_bounds import clamp


class ClampTests(unittest.TestCase):
    def test_inside_interval(self):
        self.assertEqual(clamp(3, 0, 10), 3)

    def test_below_lower_bound(self):
        self.assertEqual(clamp(-2, 0, 10), 0)

    def test_exact_upper_bound(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_exact_lower_bound(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_above_upper_bound_returns_upper(self):
        self.assertEqual(clamp(12, 0, 10), 10)
        self.assertEqual(clamp(11, 0, 10), 10)
        self.assertEqual(clamp(10**9, 0, 10), 10)

    def test_above_upper_bound_float_returns_upper(self):
        result = clamp(4.0, 0.0, 2.5)
        self.assertEqual(result, 2.5)
        self.assertIsInstance(result, float)

    def test_above_degenerate_interval(self):
        self.assertEqual(clamp(6, 5, 5), 5)


if __name__ == "__main__":
    unittest.main()
