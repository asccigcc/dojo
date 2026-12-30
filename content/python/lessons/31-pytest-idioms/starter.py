import unittest


def slugify(text):
    return "-".join(text.lower().split())


class SlugifyTest(unittest.TestCase):
    def setUp(self):
        self.samples = {"Hello World": "hello-world", "  a   b ": "a-b"}

    def test_simple(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_spaces(self):
        self.assertEqual(slugify("  a   b "), "a-b")

    def test_single_word(self):
        self.assertEqual(slugify("One"), "one")

    def test_empty(self):
        self.assertEqual(slugify(""), "")
