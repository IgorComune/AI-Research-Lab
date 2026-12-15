"""Run with: python3 -m unittest discover -s tests -v"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import validate_templates as vt  # noqa: E402


class TemplateValidationTest(unittest.TestCase):
    def test_repository_templates_are_valid(self):
        self.assertEqual(vt.validate(), [])

    def test_flat_yaml_parser(self):
        cfg = vt.parse_flat_yaml('schema_version: "1"\ndescription: "x"\nenv:\n  A: b\n')
        self.assertEqual(cfg["schema_version"], "1")
        self.assertNotIn("A", cfg)

    def test_front_matter_parser_folded_description(self):
        fm = vt.parse_front_matter("---\nname: demo\ndescription: >-\n  multi\n  line\n---\nbody")
        self.assertEqual(fm["name"], "demo")
        self.assertIn("multi line", fm["description"])

    def test_forbidden_field_detected(self):
        self.assertIn("harness", vt.FORBIDDEN & vt.parse_flat_yaml("harness: claude\n").keys())


if __name__ == "__main__":
    unittest.main()
