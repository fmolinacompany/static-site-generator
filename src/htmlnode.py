from textnode import TextType, TextNode

def text_node_to_html_node(text_node):
	if not isinstance(text_node, TextNode):
		raise ValueError("Input must be a TextNode")
	if text_node.text_type == TextType.TEXT:
		return LeafNode(None, text_node.text)
	elif text_node.text_type == TextType.BOLD:
		return LeafNode("b", text_node.text)
	elif text_node.text_type == TextType.ITALIC:
		return LeafNode("i", text_node.text)
	elif text_node.text_type == TextType.CODE:
		return LeafNode("code", text_node.text)
	elif text_node.text_type == TextType.LINK:
		if not text_node.url:
			raise ValueError("LINK TextNode must have a url")
		return LeafNode("a", text_node.text, {"href": text_node.url})
	elif text_node.text_type == TextType.IMAGE:
		if not text_node.url:
			raise ValueError("IMAGE TextNode must have a url")
		return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
	else:
		raise ValueError(f"Unknown TextType: {text_node.text_type}")
class HTMLNode:
	def __init__(self, tag=None, value=None, children=None, props=None):
		self.tag = tag
		self.value = value
		self.children = children
		self.props = props

	def to_html(self):
		raise NotImplementedError("to_html must be implemented by subclasses")

	def props_to_html(self):
		if not self.props:
			return ""
		return "".join(f' {key}="{value}"' for key, value in self.props.items())

	def __repr__(self):
		return f"HTMLNode(tag={self.tag!r}, value={self.value!r}, children={self.children!r}, props={self.props!r})"

class LeafNode(HTMLNode):
	def __init__(self, tag, value, props=None):
		if tag is None and value is None:
			raise ValueError("LeafNode must have at least a value or a tag.")
		super().__init__(tag=tag, value=value, children=None, props=props)

	def to_html(self):
		if self.value is None:
			raise ValueError("LeafNode must have a value.")
		if self.tag is None:
			return self.value
		return f"<{self.tag}{self.props_to_html()}>" + str(self.value) + f"</{self.tag}>"

	def __repr__(self):
		return f"LeafNode(tag={self.tag!r}, value={self.value!r}, props={self.props!r})"

class ParentNode(HTMLNode):
	def __init__(self, tag, children, props=None):
		if tag is None:
			raise ValueError("ParentNode must have a tag.")
		if children is None:
			raise ValueError("ParentNode must have children.")
		super().__init__(tag=tag, value=None, children=children, props=props)

	def to_html(self):
		if self.tag is None:
			raise ValueError("ParentNode must have a tag.")
		if self.children is None:
			raise ValueError("ParentNode must have children.")
		children_html = "".join(child.to_html() for child in self.children)
		return f"<{self.tag}{self.props_to_html()}>" + children_html + f"</{self.tag}>"

	def __repr__(self):
		return f"ParentNode(tag={self.tag!r}, children={self.children!r}, props={self.props!r})"

