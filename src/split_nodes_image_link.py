from textnode import TextNode, TextType
from markdown_extractors import extract_markdown_images, extract_markdown_links

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if not isinstance(node, TextNode) or node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        images = extract_markdown_images(text)
        if not images:
            new_nodes.append(node)
            continue
        curr_text = text
        while True:
            images = extract_markdown_images(curr_text)
            if not images:
                if curr_text:
                    new_nodes.append(TextNode(curr_text, TextType.TEXT))
                break
            alt, url = images[0]
            split_str = f"![{alt}]({url})"
            before, sep, after = curr_text.partition(split_str)
            if before != "":
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))
            curr_text = after
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if not isinstance(node, TextNode) or node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        text = node.text
        links = extract_markdown_links(text)
        if not links:
            new_nodes.append(node)
            continue
        curr_text = text
        while True:
            links = extract_markdown_links(curr_text)
            if not links:
                if curr_text:
                    new_nodes.append(TextNode(curr_text, TextType.TEXT))
                break
            anchor, url = links[0]
            split_str = f"[{anchor}]({url})"
            before, sep, after = curr_text.partition(split_str)
            if before != "":
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, url))
            curr_text = after
    return new_nodes
