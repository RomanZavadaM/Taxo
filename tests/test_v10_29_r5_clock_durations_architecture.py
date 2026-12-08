# -*- coding: utf-8 -*-
"""10.29-r5 pre-version guard for behavior-preserving clock-duration extraction."""
import inspect
import unittest
from datetime import date, datetime
from pathlib import Path

import clock_durations
import main

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15018

EXTRACTED_NAMES = (
    "parse_hours",
    "duration_minutes",
    "segment_duration",
    "_interval_overlap_minutes",
)


class ClockDurationsArchitectureR5Tests(unittest.TestCase):
    def test_preversion_identity_stays_r4_until_full_gate(self):
        self.assertEqual(main.APP_VERSION, "10.29-r4")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r4\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r4\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_main_reexports_exact_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(clock_durations)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(clock_durations, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)
        self.assertNotIn(".execute(", module_source)
        self.assertNotIn("import workspace", module_source)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        self.assertLessEqual(
            len((ROOT / "main.py").read_text("utf-8").splitlines()),
            MAX_MAIN_LINES,
        )

    def test_start_preflight_requires_extracted_module(self):
        self.assertIn(
            r"src\taxo\clock_durations.py",
            (ROOT / "START.bat").read_text("utf-8"),
        )

    def test_parse_hours_contract_is_unchanged(self):
        self.assertEqual(clock_durations.parse_hours("08:00", "09:30"), 1.5)
        self.assertEqual(clock_durations.parse_hours("23:00", "01:30"), 2.5)
        self.assertEqual(clock_durations.parse_hours("bad", "01:30"), 0.0)

    def test_duration_minutes_contract_is_unchanged(self):
        self.assertEqual(clock_durations.duration_minutes("08:00", "09:15"), 75)
        self.assertEqual(clock_durations.duration_minutes("23:30", "01:00"), 90)
        self.assertEqual(clock_durations.duration_minutes("08:00", "08:00"), 1440)

    def test_segment_duration_contract_is_unchanged(self):
        self.assertEqual(clock_durations.segment_duration("08:00", "09:30"), 1.5)

    def test_interval_overlap_contract_is_unchanged(self):
        start = datetime(2026, 12, 7, 23, 30)
        end = datetime(2026, 12, 8, 1, 15)
        self.assertEqual(
            clock_durations._interval_overlap_minutes(start, end, date(2026, 12, 7)),
            30,
        )
        self.assertEqual(
            clock_durations._interval_overlap_minutes(start, end, date(2026, 12, 8)),
            75,
        )


if __name__ == "__main__":
    unittest.main()
