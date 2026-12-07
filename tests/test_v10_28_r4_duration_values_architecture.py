# -*- coding: utf-8 -*-
"""10.28-r4 — behavior-preserving duration helper extraction guard."""
import inspect
import unittest
from pathlib import Path

import duration_values
import main

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15414

EXTRACTED_NAMES = (
    "hours_value_to_minutes",
    "minutes_to_db_hours",
    "minutes_hhmm",
    "minutes_decimal",
    "minutes_dual",
    "hours_value_hhmm",
    "signed_hours_hhmm",
)


class DurationValuesArchitectureR4Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertIn(main.APP_VERSION, ("10.28-r4", "10.28-r5", "10.28-r6", "10.28-r7", "10.28-r8", "10.28-r10"))
        self.assertIn((ROOT / "VERSION.txt").read_text("utf-8"), ("Version: 10.28-r4\n", "Version: 10.28-r5\n", "Version: 10.28-r7\n", "Version: 10.28-r8\n", "Version: 10.28-r10\n"))
        self.assertIn((ROOT / ".release" / "full-current").read_text("utf-8"), ("10.28-r4\n", "10.28-r5\n", "10.28-r7\n", "10.28-r10\n"))
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.28-r3\n")

    def test_main_reexports_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(duration_values)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(duration_values, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_start_preflight_requires_extracted_module(self):
        source = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn(r"src\taxo\duration_values.py", source)

    def test_supported_duration_inputs_are_unchanged(self):
        self.assertEqual(duration_values.hours_value_to_minutes(None), 0)
        self.assertEqual(duration_values.hours_value_to_minutes(""), 0)
        self.assertEqual(duration_values.hours_value_to_minutes("2:30"), 150)
        self.assertEqual(duration_values.hours_value_to_minutes("2.5"), 150)
        self.assertEqual(duration_values.hours_value_to_minutes("2,5"), 150)
        self.assertEqual(duration_values.hours_value_to_minutes("2.42"), 145)
        self.assertEqual(duration_values.hours_value_to_minutes("8.92"), 535)
        with self.assertRaisesRegex(ValueError, "Невірна тривалість"):
            duration_values.hours_value_to_minutes("-1")
        with self.assertRaisesRegex(ValueError, "Невірна тривалість"):
            duration_values.hours_value_to_minutes("2:90")

    def test_display_contract_is_unchanged(self):
        self.assertEqual(duration_values.minutes_to_db_hours(150), 2.5)
        self.assertEqual(duration_values.minutes_hhmm(150), "2:30")
        self.assertEqual(duration_values.minutes_decimal(150), 2.5)
        self.assertEqual(duration_values.minutes_dual(150), "2:30 (2.50 год)")
        self.assertEqual(duration_values.hours_value_hhmm("2,5"), "2:30")
        self.assertEqual(duration_values.hours_value_hhmm("bad"), "bad")
        self.assertEqual(duration_values.signed_hours_hhmm("2.5"), "+2:30")
        self.assertEqual(duration_values.signed_hours_hhmm("-0.75"), "-0:45")
        self.assertEqual(duration_values.signed_hours_hhmm("0"), "0:00")
        self.assertEqual(duration_values.signed_hours_hhmm("bad"), "bad")


if __name__ == "__main__":
    unittest.main()
