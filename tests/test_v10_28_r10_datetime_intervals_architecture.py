# -*- coding: utf-8 -*-
"""10.28-r10 — behavior-preserving datetime interval extraction guard."""
import inspect
import unittest
from datetime import datetime, timedelta
from pathlib import Path

import datetime_intervals
import main

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15141

EXTRACTED_NAMES = (
    "_merge_dt_intervals",
    "_subtract_dt_intervals",
)


class DatetimeIntervalsArchitectureR10Tests(unittest.TestCase):
    def test_candidate_identity_stays_pre_version_until_full_gate(self):
        self.assertIn(main.APP_VERSION, ("10.28-r9", "10.28-r10"))
        self.assertIn(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            ("Version: 10.28-r9\n", "Version: 10.28-r10\n"),
        )
        self.assertIn(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            ("10.28-r9\n", "10.28-r10\n"),
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )

    def test_main_reexports_exact_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(datetime_intervals)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(datetime_intervals, name))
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
        self.assertIn(r"src\taxo\datetime_intervals.py", source)

    def test_merge_contract_is_unchanged(self):
        base = datetime(2026, 12, 6, 8, 0)
        intervals = [
            (base, base + timedelta(hours=2)),
            (base + timedelta(hours=1), base + timedelta(hours=3)),
            (base + timedelta(hours=3), base + timedelta(hours=4)),
            (base + timedelta(hours=5), base + timedelta(hours=6)),
            (base + timedelta(hours=7), base + timedelta(hours=7)),
            (None, base + timedelta(hours=9)),
        ]
        self.assertEqual(
            datetime_intervals._merge_dt_intervals(intervals),
            [
                (base, base + timedelta(hours=4)),
                (base + timedelta(hours=5), base + timedelta(hours=6)),
            ],
        )

    def test_subtract_contract_is_unchanged(self):
        base = datetime(2026, 12, 6, 8, 0)
        self.assertEqual(
            datetime_intervals._subtract_dt_intervals(
                base,
                base + timedelta(hours=6),
                [
                    (base + timedelta(hours=1), base + timedelta(hours=2)),
                    (base + timedelta(hours=3), base + timedelta(hours=5)),
                ],
            ),
            [
                (base, base + timedelta(hours=1)),
                (base + timedelta(hours=2), base + timedelta(hours=3)),
                (base + timedelta(hours=5), base + timedelta(hours=6)),
            ],
        )


if __name__ == "__main__":
    unittest.main()
