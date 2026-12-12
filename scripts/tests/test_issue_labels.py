"""Offline tests for the read-only Issue Forms label check."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_issue_labels import missing_labels  # noqa: E402


class IssueLabelTests(unittest.TestCase):
    def test_labels_are_optional_and_case_insensitive(self):
        forms = {"help.yml": {}, "review.yml": {"labels": ["Legal-Review", "help wanted"]}}
        self.assertEqual(missing_labels(forms, ["legal-review", "help wanted"]), [])

    def test_reports_all_missing_labels_with_filenames(self):
        forms = {
            "lead.yml": {"labels": ["bug", "legal-finding"]},
            "track.yml": {"labels": ["new-statute"]},
        }
        self.assertEqual(missing_labels(forms, ["bug"]), [
            "lead.yml: unknown label 'legal-finding'",
            "track.yml: unknown label 'new-statute'",
        ])

    def test_empty_inputs_do_not_look_like_success(self):
        with self.assertRaisesRegex(ValueError, "empty label list"):
            missing_labels({"lead.yml": {}}, [" "])
        with self.assertRaisesRegex(ValueError, "no Issue Forms"):
            missing_labels({}, ["bug"])

    def test_invalid_forms_report_the_source(self):
        for form in (None, {"labels": "bug"}, {"labels": [None]}, {"labels": [""]}):
            with self.subTest(form=form), self.assertRaisesRegex(ValueError, "bad.yml"):
                missing_labels({"bad.yml": form}, ["bug"])
