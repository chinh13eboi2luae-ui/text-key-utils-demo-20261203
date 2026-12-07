import unittest

from batches_demo import chunked


class ChunkedTests(unittest.TestCase):
    def test_full_batches(self):
        self.assertEqual(chunked([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_empty_list(self):
        self.assertEqual(chunked([], 3), [])

    def test_size_one_preserves_order(self):
        self.assertEqual(chunked([3, 1, 2], 1), [[3], [1], [2]])

    def test_non_positive_size_is_rejected(self):
        for size in (0, -2):
            with self.subTest(size=size), self.assertRaises(ValueError):
                chunked([1, 2], size)


if __name__ == "__main__":
    unittest.main()
