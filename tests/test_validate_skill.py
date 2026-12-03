import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate_skill import _parse_frontmatter  # noqa: E402


class ParseFrontmatterTest(unittest.TestCase):
    def test_single_line_description(self):
        fields = _parse_frontmatter("---\nname: demo\ndescription: one line\n---\n")
        self.assertEqual(fields["name"], "demo")
        self.assertEqual(fields["description"], "one line")

    def test_multi_line_description_is_joined(self):
        text = (
            "---\n"
            "name: demo\n"
            "description: >\n"
            "  Reviews position sizing, VaR and stress tests\n"
            "  before you put on a trade.\n"
            "version: 1.0.0\n"
            "---\n"
        )
        fields = _parse_frontmatter(text)
        self.assertEqual(
            fields["description"],
            "Reviews position sizing, VaR and stress tests before you put on a trade.",
        )
        self.assertEqual(fields["version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
