from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update_project_status as status  # noqa: E402


class ProjectStatusTests(unittest.TestCase):
    def test_clean_removes_newlines_and_escapes_table_columns(self):
        self.assertEqual(status.clean("alpha|beta\nsecond"), r"alpha\|beta second")

    def test_pull_request_event_summary_is_descriptive(self):
        previous = status.EVENT_NAME
        try:
            status.EVENT_NAME = "pull_request"
            summary = status.event_summary({
                "action": "opened",
                "pull_request": {"number": 7, "title": "Add local project browser"},
            })
            self.assertIn("PR #7 opened", summary)
            self.assertIn("local project browser", summary)
        finally:
            status.EVENT_NAME = previous

    def test_embedded_event_history_round_trips(self):
        markdown = (
            "# Generated status\n"
            + status.START
            + '{"events":[{"key":"42:1","actor":"tester"}]}'
            + status.END
        )
        events = status.history_from(markdown)
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["key"], "42:1")

    def test_missing_or_corrupt_history_is_empty(self):
        self.assertEqual(status.history_from("# no markers"), [])
        broken = status.START + "{not-json}" + status.END
        self.assertEqual(status.history_from(broken), [])


if __name__ == "__main__":
    unittest.main()
