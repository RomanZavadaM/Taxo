# -*- coding: utf-8 -*-
"""10.29-r2 pre-version guard for behavior-preserving calendar helper extraction."""
import inspect
import unittest
from datetime import date
from pathlib import Path

import calendar_values
import main

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15120

EXTRACTED_NAMES = (
    "fmt_date",
    "month_dates",
    "month_name_ua",
)


class CalendarValuesArchitectureR2Tests(unittest.TestCase):
    def test_candidate_identity_stays_r1_until_full_gate(self):
        self.assertEqual(main.APP_VERSION, "10.29-r1")
        self.assertEqual(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            "Version: 10.29-r1\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            "10.29-r1\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.29-r1\n",
        )

    def test_main_reexports_exact_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(calendar_values)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(calendar_values, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)
        self.assertNotIn(".execute(", module_source)

    def test_month_name_constant_is_reexported_without_type_change(self):
        self.assertIs(main.MONTH_NAMES_UA, calendar_values.MONTH_NAMES_UA)
        self.assertIsInstance(calendar_values.MONTH_NAMES_UA, list)
        self.assertEqual(len(calendar_values.MONTH_NAMES_UA), 12)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_start_preflight_requires_extracted_module(self):
        source = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn(r"src\taxo\calendar_values.py", source)

    def test_fmt_date_contract_is_unchanged(self):
        self.assertEqual(calendar_values.fmt_date("2026-12-08"), "08.12.2026")
        self.assertEqual(calendar_values.fmt_date(s="2026-12-08"), "08.12.2026")
        self.assertEqual(calendar_values.fmt_date(""), "")
        self.assertEqual(calendar_values.fmt_date(None), "")
        self.assertEqual(calendar_values.fmt_date("legacy"), "legacy")

    def test_month_dates_contract_is_unchanged(self):
        days = calendar_values.month_dates(2024, 2)
        self.assertEqual(days[0], date(2024, 2, 1))
        self.assertEqual(days[-1], date(2024, 2, 29))
        self.assertEqual(len(days), 29)

    def test_month_name_contract_is_unchanged(self):
        self.assertEqual(calendar_values.month_name_ua(1), "Січень")
        self.assertEqual(calendar_values.month_name_ua("12"), "Грудень")
        self.assertEqual(calendar_values.month_name_ua("bad"), "bad")


if __name__ == "__main__":
    unittest.main()
