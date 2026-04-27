import unittest
from block_types import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_paragraph(self):
        self.assertEqual(block_to_block_type("just some text"), BlockType.PARAGRAPH)

    def test_paragraph_looks_like_ordered_list_wrong_start(self):
        block = "2. starts at two\n3. not valid"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraph_looks_like_ordered_list_gap(self):
        block = "1. first\n3. skips two"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_heading_one(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)

    def test_heading_six(self):
        self.assertEqual(block_to_block_type("###### Heading"), BlockType.HEADING)

    def test_heading_seven_hashes_is_paragraph(self):
        self.assertEqual(block_to_block_type("####### Too many"), BlockType.PARAGRAPH)

    def test_heading_no_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("##NoSpace"), BlockType.PARAGRAPH)

    def test_code_block(self):
        block = "```\nsome code\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_multiline(self):
        block = "```\nline one\nline two\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_block_no_newline_after_backticks_is_paragraph(self):
        self.assertEqual(block_to_block_type("```no newline```"), BlockType.PARAGRAPH)

    def test_quote_single_line(self):
        self.assertEqual(block_to_block_type(">quoted text"), BlockType.QUOTE)

    def test_quote_with_space(self):
        self.assertEqual(block_to_block_type("> quoted text"), BlockType.QUOTE)

    def test_quote_multiline(self):
        block = ">line one\n>line two\n>line three"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_one_line_missing_marker_is_paragraph(self):
        block = ">line one\nline two without marker"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_unordered_list_single(self):
        self.assertEqual(block_to_block_type("- item"), BlockType.UNORDERED_LIST)

    def test_unordered_list_multiline(self):
        block = "- first\n- second\n- third"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_missing_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("-no space"), BlockType.PARAGRAPH)

    def test_unordered_list_one_bad_line_is_paragraph(self):
        block = "- good\nbad line\n- also good"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_single(self):
        self.assertEqual(block_to_block_type("1. item"), BlockType.ORDERED_LIST)

    def test_ordered_list_multiline(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_missing_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("1.no space"), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
