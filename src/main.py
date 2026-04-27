import os
import shutil
import sys

from textnode import TextNode, TextType
from htmlnode import LeafNode, ParentNode, text_node_to_html_node
from block_types import BlockType, block_to_block_type
from text_to_textnodes import text_to_textnodes


def markdown_to_blocks(markdown):
    markdown = markdown.replace('\r\n', '\n').replace('\r', '\n')
    blocks = markdown.split('\n\n')
    return [block.strip() for block in blocks if block.strip()]


def text_to_children(text):
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def paragraph_to_html_node(block):
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block):
    level = len(block) - len(block.lstrip("#"))
    text = block[level + 1:]
    return ParentNode(f"h{level}", text_to_children(text))


def code_to_html_node(block):
    text = block[4:-3]
    code_node = text_node_to_html_node(TextNode(text, TextType.CODE))
    return ParentNode("pre", [code_node])


def quote_to_html_node(block):
    lines = []
    for line in block.split("\n"):
        if line.startswith("> "):
            lines.append(line[2:])
        else:
            lines.append(line[1:])
    return ParentNode("blockquote", text_to_children("\n".join(lines)))


def unordered_list_to_html_node(block):
    items = [line[2:] for line in block.split("\n")]
    return ParentNode("ul", [ParentNode("li", text_to_children(item)) for item in items])


def ordered_list_to_html_node(block):
    items = [line.split(". ", 1)[1] for line in block.split("\n")]
    return ParentNode("ol", [ParentNode("li", text_to_children(item)) for item in items])


def block_to_html_node(block):
    block_type = block_to_block_type(block)
    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)
    if block_type == BlockType.CODE:
        return code_to_html_node(block)
    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)
    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)
    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)
    raise ValueError(f"Unknown block type: {block_type}")


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    return ParentNode("div", [block_to_html_node(block) for block in blocks])


def extract_title(markdown):
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No h1 header found in markdown")


def generate_page(from_path, template_path, dest_path, basepath="/"):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    with open(template_path) as f:
        template = f.read()
    content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    html = template.replace("{{ Title }}", title).replace("{{ Content }}", content)
    html = html.replace('href="/', f'href="{basepath}')
    html = html.replace('src="/', f'src="{basepath}')
    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(html)


def copy_static(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.mkdir(dst)
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
        if os.path.isfile(src_path):
            print(f"Copying {src_path} -> {dst_path}")
            shutil.copy(src_path, dst_path)
        else:
            copy_static(src_path, dst_path)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    for entry in os.listdir(dir_path_content):
        src = os.path.join(dir_path_content, entry)
        dst = os.path.join(dest_dir_path, entry)
        if os.path.isfile(src):
            if entry.endswith(".md"):
                generate_page(src, template_path, dst[:-3] + ".html", basepath)
        else:
            generate_pages_recursive(src, template_path, dst, basepath)


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    copy_static("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


main()
