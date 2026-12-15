"""Run with: python3 -m unittest discover -s tests -v"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_links as cl  # noqa: E402


class CheckLinksTest(unittest.TestCase):
    def test_repository_has_no_broken_links(self):
        self.assertEqual([p for f in cl.markdown_files() for p in cl.broken_links(f)], [])

    def test_detects_broken_and_ignores_external_and_code(self):
        with tempfile.TemporaryDirectory(dir=cl.ROOT) as tmp:
            md = Path(tmp) / "doc.md"
            (Path(tmp) / "ok.md").write_text("x")
            md.write_text(
                "[ok](ok.md#part) [web](https://example.com) [anchor](#top)\n"
                "[bad](missing.md)\n```\n[in code](nope.md)\n```\n"
            )
            problems = cl.broken_links(md)
        self.assertEqual(len(problems), 1)
        self.assertIn("missing.md", problems[0])


if __name__ == "__main__":
    unittest.main()
