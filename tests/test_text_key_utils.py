import unittest

from text_key_utils import slugify


class SlugifyTests(unittest.TestCase):
    def test_single_space(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_surrounding_whitespace(self):
        self.assertEqual(slugify("  Hello World  "), "hello-world")

    def test_empty_input(self):
        self.assertEqual(slugify(""), "")


if __name__ == "__main__":
    unittest.main()
