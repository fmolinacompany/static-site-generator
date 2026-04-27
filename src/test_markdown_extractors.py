import unittest
from markdown_extractors import extract_markdown_images, extract_markdown_links

class TestMarkdownExtractors(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_images(self):
        text = "Here is ![img1](url1) and ![img2](url2)"
        matches = extract_markdown_images(text)
        self.assertListEqual([
            ("img1", "url1"),
            ("img2", "url2"),
        ], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual([
            ("to boot dev", "https://www.boot.dev")
        ], matches)

    def test_extract_multiple_links(self):
        text = "[one](url1) and [two](url2)"
        matches = extract_markdown_links(text)
        self.assertListEqual([
            ("one", "url1"),
            ("two", "url2"),
        ], matches)

    def test_no_images(self):
        text = "No images here!"
        matches = extract_markdown_images(text)
        self.assertListEqual([], matches)

    def test_no_links(self):
        text = "No links here!"
        matches = extract_markdown_links(text)
        self.assertListEqual([], matches)

    def test_images_and_links(self):
        text = "![img](imgurl) and [link](linkurl)"
        images = extract_markdown_images(text)
        links = extract_markdown_links(text)
        self.assertListEqual([("img", "imgurl")], images)
        self.assertListEqual([("link", "linkurl")], links)

    def test_image_with_empty_alt(self):
        text = "![  ](url)"
        matches = extract_markdown_images(text)
        self.assertListEqual([("  ", "url")], matches)

    def test_link_with_empty_text(self):
        text = "[](url)"
        matches = extract_markdown_links(text)
        self.assertListEqual([("", "url")], matches)

if __name__ == "__main__":
    unittest.main()
