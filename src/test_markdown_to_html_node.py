import unittest
from main import markdown_to_html_node


class TestMarkdownToHtmlNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        md = "## Hello **world**"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h2>Hello <b>world</b></h2></div>")

    def test_all_heading_levels(self):
        for level in range(1, 7):
            md = f"{'#' * level} Heading {level}"
            node = markdown_to_html_node(md)
            self.assertEqual(node.to_html(), f"<div><h{level}>Heading {level}</h{level}></div>")

    def test_quote(self):
        md = "> This is a quote\n> with two lines"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a quote\nwith two lines</blockquote></div>",
        )

    def test_quote_no_space_after_marker(self):
        md = ">tight quote"
        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><blockquote>tight quote</blockquote></div>")

    def test_unordered_list(self):
        md = "- item one\n- item **two**\n- item three"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>item one</li><li>item <b>two</b></li><li>item three</li></ul></div>",
        )

    def test_ordered_list(self):
        md = "1. first\n2. second\n3. _third_"
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>first</li><li>second</li><li><i>third</i></li></ol></div>",
        )

    def test_mixed_blocks(self):
        md = """
# Title

A paragraph.

- one
- two
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Title</h1><p>A paragraph.</p><ul><li>one</li><li>two</li></ul></div>",
        )


if __name__ == "__main__":
    unittest.main()
