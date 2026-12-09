# -*- coding: utf-8 -*-
"""10.29-r6 pre-version guard for report-export helper extraction."""
import inspect
import unittest
from datetime import date
from pathlib import Path

import main
import report_export_values

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15004

EXTRACTED = (
    "format_hours",
    "_month_export_items",
    "_default_export_day_type",
)


class ReportExportValuesArchitectureR6Tests(unittest.TestCase):
    def test_preversion_identity_stays_r5_until_full_gate(self):
        self.assertEqual(main.APP_VERSION, "10.29-r5")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r5\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r5\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_main_reexports_extracted_helpers(self):
        source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(report_export_values)
        for name in EXTRACTED:
            self.assertIs(getattr(main, name), getattr(report_export_values, name))
            self.assertNotIn("def %s(" % name, source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)
        self.assertNotIn(".execute(", module_source)

    def test_main_no_growth_budget_is_tightened(self):
        current = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current, MAX_MAIN_LINES)

    def test_start_requires_report_export_values_module(self):
        source = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn(r"src\taxo\report_export_values.py", source)

    def test_format_hours_contract(self):
        self.assertEqual(report_export_values.format_hours(8), "8")
        self.assertEqual(report_export_values.format_hours(8.5), "8.5")
        self.assertEqual(report_export_values.format_hours("8.25"), "8.25")
        self.assertEqual(report_export_values.format_hours("bad"), "0")

    def test_month_export_items_preserves_all_calendar_days(self):
        rows = [{"work_date": "2026-02-02", "id": 7}]
        items = report_export_values._month_export_items(2026, 2, rows)
        self.assertEqual(len(items), 28)
        self.assertEqual(items[0], (date(2026, 2, 1), None))
        self.assertEqual(items[1][0], date(2026, 2, 2))
        self.assertIs(items[1][1], rows[0])
        self.assertEqual(items[-1][0], date(2026, 2, 28))

    def test_default_export_day_type_contract(self):
        self.assertEqual(report_export_values._default_export_day_type(date(2026, 12, 12)), "Вихідний")
        self.assertEqual(report_export_values._default_export_day_type(date(2026, 12, 14)), "")


if __name__ == "__main__":
    unittest.main()
