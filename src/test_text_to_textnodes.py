import unittest
from textnode import TextNode, TextType
from text_to_textnodes import text_to_textnodes

class TestTextToTextNodes(unittest.TestCase):
    def test_full_example(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        )
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertListEqual(nodes, expected)

    def test_only_text(self):
        text = "Just plain text."
        nodes = text_to_textnodes(text)
        self.assertListEqual(nodes, [TextNode("Just plain text.", TextType.TEXT)])

    def test_multiple_formats(self):
        text = "**bold** _italic_ `code`"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("bold", TextType.BOLD),
            TextNode(" ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("code", TextType.CODE),
        ]
        self.assertListEqual(nodes, expected)

    def test_image_and_link(self):
        text = "![img](url) and [link](url2)"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("img", TextType.IMAGE, "url"),
            TextNode(" and ", TextType.TEXT),
            TextNode("link", TextType.LINK, "url2"),
        ]
        self.assertListEqual(nodes, expected)

    def test_nested_delimiters(self):
        text = "**bold _italic_**"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("bold _italic_", TextType.BOLD),
        ]
        self.assertListEqual(nodes, expected)

if __name__ == "__main__":
    unittest.main()
