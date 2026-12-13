import unittest

from domain import EXAMPLE, analyse


class FormatTests(unittest.TestCase):
    def test_default_mismatch(self):
        result = analyse(EXAMPLE)
        self.assertEqual((result["file_format"], result["package_format"]), ("md", "rst"))
        self.assertTrue(result["package_default_used"])
        self.assertTrue(result["review"])

    def test_unknowns_are_not_matches(self):
        result = analyse({"filename": "README.MD", "content_type": "text/markdown; charset=UTF-8"})
        self.assertIsNone(result["file_format"])
        self.assertIsNone(result["package_format"])
        self.assertEqual(len(result["review"]), 2)

    def test_lines_are_local_to_excerpt_and_bounded(self):
        data = {"filename": "README.rst", "excerpt": "Title\n" + ".. include:: sample\n" * 30}
        result = analyse(data)
        self.assertEqual(result["possible_directive_count"], 30)
        self.assertEqual(result["first_directive_lines"], list(range(2, 22)))
        data.update(filename="README.md", content_type="text/markdown")
        self.assertFalse(analyse(data)["review"])
