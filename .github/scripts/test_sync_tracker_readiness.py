import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from sync_country_tracker import (COUNTRIES, END, LEGACY, START, TITLE,
                                  read_statuses, render, sync, update_body)


def statuses():
    return {code: "researching" for code, _, _ in COUNTRIES}


class CountryTrackerTests(unittest.TestCase):
    def setUp(self):
        self.body = "## Goal\n\nKeep me.\n\n## Country checklist\n\n" + LEGACY + \
                    "\n\n## What to research\n\nKeep this too."
        self.statuses = statuses()

    def test_migration_and_idempotence(self):
        self.statuses["ug"] = "spec done"
        body = update_body(self.body, self.statuses)
        self.assertIn("Keep me.", body)
        self.assertIn("Keep this too.", body)
        self.assertIn("- [x] [🇺🇬 Uganda]", body)
        self.assertIn("- [ ] [🇳🇬 Nigeria]", body)
        self.assertIn("#30, #31", body)
        self.assertIn("- [ ] [🇨🇮 Côte d\'Ivoire]", body)
        self.assertIn("#72, #127, #13", body)
        self.assertEqual(sum(line.startswith("- [") for line in body.splitlines()), 7)
        self.assertEqual(body.count(START), 1)
        self.assertEqual(body.count(END), 1)
        self.assertEqual(update_body(body, self.statuses), body)

    def test_promotions_and_regression(self):
        self.statuses.update(ug="implementing", ng="validators + adapters shipped")
        body = update_body(self.body, self.statuses)
        self.assertEqual(body.count("- [x]"), 2)
        self.statuses["ug"] = "researching"
        revised = update_body(body, self.statuses)
        self.assertIn("- [ ] [🇺🇬 Uganda]", revised)
        self.assertEqual(revised.count("- [x]"), 1)

    def test_manual_checkbox_changes_can_migrate(self):
        body = self.body.replace("- [x]", "- [ ]")
        self.assertIn(START, update_body(body, self.statuses))

    def test_reject_changed_legacy_or_malformed_markers(self):
        with self.assertRaises(ValueError):
            update_body(self.body.replace("Nigeria", "Changed"), self.statuses)
        with self.assertRaises(ValueError):
            update_body(self.body + START, self.statuses)
        with self.assertRaises(ValueError):
            update_body(self.body + END + START, self.statuses)

    def test_read_statuses_and_invalid_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for code, _, _ in COUNTRIES:
                directory = root / "countries" / code
                directory.mkdir(parents=True)
                (directory / "README.md").write_text(
                    "> **Status:** 🟡 **researching** · 🟢 spec done\n",
                    encoding="utf-8")
            self.assertEqual(read_statuses(root), self.statuses)
            (root / "countries/ug/README.md").write_text(
                "> **Status:** 🟡 researching · 🟢 spec done\n",
                encoding="utf-8")
            with self.assertRaises(ValueError):
                read_statuses(root)

    @patch.dict(os.environ, {"GITHUB_REPOSITORY": "okavang0/Okavango",
                             "GITHUB_REF": "refs/heads/main"})
    @patch("sync_country_tracker.read_statuses")
    @patch("sync_country_tracker.api")
    def test_sync_writes_only_body_once_and_skips_noop(self, api, read):
        read.return_value = self.statuses
        issue = {"title": TITLE, "state": "open", "body": self.body}
        api.side_effect = [issue, issue, {}]
        sync(Path("."))
        self.assertEqual(api.call_count, 3)
        self.assertEqual(set(api.call_args.args[1]), {"body"})
        api.reset_mock()
        api.side_effect = [{"title": TITLE, "state": "open",
                            "body": update_body(self.body, self.statuses)}]
        sync(Path("."))
        self.assertEqual(api.call_count, 1)

    @patch.dict(os.environ, {"GITHUB_REPOSITORY": "okavang0/Okavango",
                             "GITHUB_REF": "refs/heads/main"})
    @patch("sync_country_tracker.read_statuses")
    @patch("sync_country_tracker.api")
    def test_closed_or_changed_tracker_never_written(self, api, read):
        read.return_value = self.statuses
        issue = {"title": TITLE, "state": "open", "body": self.body}
        api.side_effect = [{**issue, "state": "closed"}]
        sync(Path("."))
        self.assertEqual(api.call_count, 1)
        api.reset_mock()
        api.side_effect = [issue, {**issue, "body": self.body + " changed"}]
        with self.assertRaises(RuntimeError):
            sync(Path("."))
        self.assertEqual(api.call_count, 2)

    @patch.dict(os.environ, {"GITHUB_REPOSITORY": "okavang0/Okavango",
                             "GITHUB_REF": "refs/heads/untrusted"})
    @patch("sync_country_tracker.api")
    def test_non_main_ref_never_writes(self, api):
        with self.assertRaises(ValueError):
            sync(Path("."))
        api.assert_not_called()


if __name__ == "__main__":
    unittest.main()
