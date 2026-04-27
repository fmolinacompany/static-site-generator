import unittest
from htmlnode import LeafNode, ParentNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        )

    def test_to_html_with_props(self):
        child = LeafNode("span", "child")
        parent = ParentNode("div", [child], props={"class": "container"})
        self.assertEqual(parent.to_html(), '<div class="container"><span>child</span></div>')

    def test_repr(self):
        node = ParentNode("ul", [LeafNode("li", "item")], props={"id": "list"})
        rep = repr(node)
        self.assertIn("ParentNode", rep)
        self.assertIn("ul", rep)
        self.assertIn("li", rep)
        self.assertIn("id", rep)

    def test_raises_no_tag(self):
        with self.assertRaises(ValueError):
            ParentNode(None, [LeafNode("li", "item")])

    def test_raises_no_children(self):
        with self.assertRaises(ValueError):
            ParentNode("ul", None)

if __name__ == "__main__":
    unittest.main()
