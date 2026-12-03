import unittest

from text_key_utils import slugify


class SlugifyTests(unittest.TestCase):
    def test_single_space(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_surrounding_whitespace(self):
        self.assertEqual(slugify("  Hello World  "), "hello-world")

    def test_empty_input(self):
        self.assertEqual(slugify(""), "")

    def test_repeated_spaces_collapse_to_single_hyphen(self):
        self.assertEqual(slugify("  Hello   World  "), "hello-world")

    def test_tabs_separate_words(self):
        self.assertEqual(slugify("Hello\tWorld"), "hello-world")
        self.assertEqual(slugify("Hello\t\tWorld"), "hello-world")
        self.assertEqual(slugify("Hello \t World"), "hello-world")
        self.assertEqual(slugify("\tA  B\tC "), "a-b-c")

    def test_whitespace_only_input(self):
        for text in (" ", "   ", "\t", " \t \t "):
            with self.subTest(text=text):
                self.assertEqual(slugify(text), "")


if __name__ == "__main__":
    unittest.main()
