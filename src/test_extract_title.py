import unittest
from main import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#   Spaces  "), "Spaces")

    def test_with_document(self):
        md = "Some intro\n\n# My Title\n\nSome body"
        self.assertEqual(extract_title(md), "My Title")

    def test_uses_first_h1(self):
        md = "# First\n\n# Second"
        self.assertEqual(extract_title(md), "First")

    def test_h2_not_title(self):
        with self.assertRaises(ValueError):
            extract_title("## Not an h1")

    def test_no_header_raises(self):
        with self.assertRaises(ValueError):
            extract_title("Just a paragraph with no heading.")

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            extract_title("")


if __name__ == "__main__":
    unittest.main()
