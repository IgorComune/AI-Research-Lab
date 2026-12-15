"""Run with: python3 -m unittest discover -s tests -v"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import team_report as tr  # noqa: E402

SAMPLE = [
    {
        "name": "eng-1",
        "template": "software-engineer",
        "phase": "running",
        "activity": "completed",
        "created": "2026-12-15T22:05:00.123456789Z",
        "lastActivityEvent": "2026-12-15T22:06:30Z",
    },
    {
        "name": "qa-1",
        "template": "qa-engineer",
        "phase": "suspended",
        "activity": "idle",
        "created": "2026-12-15T22:06:00Z",
        "lastActivityEvent": "0001-01-01T00:00:00Z",
        "lastSeen": "2026-12-15T22:08:00Z",
    },
]


class TeamReportTest(unittest.TestCase):
    def test_parse_nanoseconds_and_zero_time(self):
        self.assertEqual(tr.parse_ts("2026-12-15T22:05:00.123456789Z").microsecond, 123456)
        self.assertIsNone(tr.parse_ts("0001-01-01T00:00:00Z"))

    def test_active_time_falls_back_to_last_seen(self):
        rows = tr.build_rows(SAMPLE, [])
        self.assertEqual(int(rows[0]["active"]), 89)
        self.assertEqual(int(rows[1]["active"]), 120)

    def test_prefix_filter_and_render(self):
        rows = tr.build_rows(SAMPLE, ["qa-"])
        self.assertEqual([r["name"] for r in rows], ["qa-1"])
        out = tr.render(rows)
        self.assertIn("| qa-1 | qa-engineer | suspended | idle |", out)
        self.assertIn("total active agent-time: 2m00s", out)


if __name__ == "__main__":
    unittest.main()
