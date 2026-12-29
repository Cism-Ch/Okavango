"""Unit tests for trusted readiness notification logic (no API writes)."""
import unittest
from unittest.mock import patch

from notify_spec_readiness import leads, locate_pr, marker, matches_run, ready_codes

REPO = "example/repo"
RUN = {
    "id": 1, "run_attempt": 2, "head_branch": "docs/update",
    "head_sha": "new-head", "head_repository": {"id": 1, "owner": {"login": "contributor"}},
    "pull_requests": [],
}
PR = {
    "number": 2, "state": "open", "merge_commit_sha": "merge",
    "head": {"repo": {"id": 1}, "ref": "docs/update", "sha": "new-head"},
    "base": {"repo": {"full_name": REPO}},
}


class NotificationTests(unittest.TestCase):
    def test_leads_from_governance(self):
        self.assertEqual(leads("| 🇳🇬 Nigeria lead | @phensteve | \x60countries/ng\x60 |\n"
                               "| 🇺🇬 Uganda lead | @coleRodneyMigisha | \x60countries/ug\x60 |\n"
                               "| Lead maintainer | @owner | Overall project |"),
                         {"ng": "phensteve", "ug": "coleRodneyMigisha"})

    def test_complete_researching_only(self):
        report = "| ng | researching | 7/7 | None | Advisory |\n| ke | researching | 6/7 | Gap | Advisory |\n| ug | spec done | 7/7 | None | Required |"
        self.assertEqual(ready_codes(report), ["ng"])

    def test_stale_and_other_repository(self):
        self.assertTrue(matches_run(PR, RUN, REPO))
        self.assertFalse(matches_run(PR, {**RUN, "head_sha": "old-head"}, REPO))
        self.assertFalse(matches_run(PR, RUN, "other/repo"))
        self.assertFalse(matches_run({**PR, "state": "closed"}, RUN, REPO))

    @patch("notify_spec_readiness.api")
    def test_fork_fallback(self, api):
        api.side_effect = [[{"number": 2}], PR]
        self.assertEqual(locate_pr(RUN, REPO), PR)
        self.assertIn("head=contributor%3Adocs%2Fupdate", api.call_args_list[0].args[0])

    @patch("notify_spec_readiness.api")
    def test_ambiguous_fallback(self, api):
        api.side_effect = [[{"number": 2}, {"number": 3}], PR, {**PR, "number": 3}]
        self.assertIsNone(locate_pr(RUN, REPO))

    def test_run_attempt_marker(self):
        self.assertNotEqual(marker(RUN), marker({**RUN, "run_attempt": 3}))


if __name__ == "__main__":
    unittest.main()
