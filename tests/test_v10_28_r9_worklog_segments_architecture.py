# -*- coding: utf-8 -*-
"""10.28-r9 — behavior-preserving worklog segment extraction guard."""
import inspect
import unittest
from pathlib import Path

import main
import worklog_segments

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15172

EXTRACTED_NAMES = (
    "_record_value",
    "interval_within",
    "_segment_work_pair",
    "segments_summary",
    "normalized_segment_intervals",
    "segment_overlap_details",
    "segments_union_minutes",
    "segments_overlap_minutes",
    "gaps_minutes",
    "gaps_summary",
    "segment_overlap_message",
    "segment_integrity_issues",
)


class WorklogSegmentsArchitectureR9Tests(unittest.TestCase):
    def test_candidate_identity_stays_pre_version_until_full_gate(self):
        self.assertIn(main.APP_VERSION, ("10.28-r8", "10.28-r9", "10.28-r10"))
        self.assertIn(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            ("Version: 10.28-r8\n", "Version: 10.28-r9\n", "Version: 10.28-r10\n"),
        )
        self.assertIn(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            ("10.28-r10\n", "10.28-r10\n"),
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )

    def test_main_reexports_exact_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(worklog_segments)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(worklog_segments, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)
        self.assertNotIn(".execute(", module_source)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_start_preflight_requires_extracted_module(self):
        source = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn(r"src\taxo\worklog_segments.py", source)

    def test_interval_and_union_contract_is_unchanged(self):
        segments = [
            {
                "start_time": "08:00", "end_time": "10:00",
                "work_start_time": "07:45", "work_end_time": "10:15",
            },
            {
                "start_time": "10:30", "end_time": "12:00",
                "work_start_time": "10:15", "work_end_time": "12:15",
            },
        ]
        self.assertTrue(worklog_segments.interval_within("23:30", "00:30", "23:00", "01:00"))
        self.assertEqual(worklog_segments.segments_union_minutes(segments, "work"), 270)
        self.assertEqual(worklog_segments.segments_overlap_minutes(segments, "work"), 0)
        self.assertEqual(worklog_segments.gaps_minutes(segments, "drive"), [30])

    def test_overlap_and_integrity_contract_is_unchanged(self):
        segments = [
            {
                "start_time": "08:00", "end_time": "10:00",
                "work_start_time": "07:45", "work_end_time": "10:15",
            },
            {
                "start_time": "10:00", "end_time": "12:00",
                "work_start_time": "10:00", "work_end_time": "12:15",
            },
        ]
        details = worklog_segments.segment_overlap_details(segments, "work")
        self.assertEqual(len(details), 1)
        self.assertEqual(details[0]["minutes"], 15)
        issues = worklog_segments.segment_integrity_issues(segments)
        self.assertTrue(any(x["kind"] == "work_overlap" for x in issues))
        self.assertFalse(any(x["kind"] == "drive_overlap" for x in issues))

    def test_incomplete_pair_is_still_reported(self):
        issues = worklog_segments.segment_integrity_issues([
            {
                "start_time": "08:00", "end_time": "",
                "work_start_time": "07:45", "work_end_time": "10:15",
            }
        ])
        self.assertTrue(any(x["kind"] == "incomplete_drive" for x in issues))


if __name__ == "__main__":
    unittest.main()
