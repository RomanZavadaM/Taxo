import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_TAXO = ROOT / "src" / "taxo"
if str(SRC_TAXO) not in sys.path:
    sys.path.insert(0, str(SRC_TAXO))

import schedule_audit_values


class ScheduleAuditValuesR8Tests(unittest.TestCase):
    def test_release_boundary_is_r8_full_and_r1_stable(self):
        import main
        self.assertEqual(main.APP_VERSION, "10.29-r8")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r8\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r8\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_findings_report_problem_count(self):
        self.assertEqual(
            schedule_audit_values.schedule_audit_day_status_text(
                {"findings": [{}, {}], "inspected_day_records": 2, "exact_day_records": 2}
            ),
            "⚠ день: 2 помилк.",
        )

    def test_empty_day_status_is_preserved(self):
        self.assertEqual(
            schedule_audit_values.schedule_audit_day_status_text(
                {"findings": [], "inspected_day_records": 0, "exact_day_records": 0}
            ),
            "○ день: записів для аудиту немає",
        )

    def test_inexact_day_status_is_preserved(self):
        self.assertEqual(
            schedule_audit_values.schedule_audit_day_status_text(
                {"findings": [], "inspected_day_records": 1, "exact_day_records": 0}
            ),
            "○ день: є запис, але точний час не задано",
        )

    def test_clean_exact_day_status_is_preserved(self):
        self.assertEqual(
            schedule_audit_values.schedule_audit_day_status_text(
                {"findings": [], "inspected_day_records": 1, "exact_day_records": 1}
            ),
            "✓ день: помилок введення немає",
        )

    def test_none_input_keeps_empty_day_behavior(self):
        self.assertEqual(
            schedule_audit_values.schedule_audit_day_status_text(None),
            "○ день: записів для аудиту немає",
        )

    def test_main_reexports_helper_without_owning_implementation(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")
        self.assertIn("from schedule_audit_values import (", source)
        self.assertNotIn("def schedule_audit_day_status_text(", source)

    def test_module_is_small_and_runtime_independent(self):
        source = (SRC_TAXO / "schedule_audit_values.py").read_text(encoding="utf-8")
        self.assertNotIn("import tkinter", source)
        self.assertNotIn("import main", source)
        self.assertNotIn("sqlite", source.lower())
        self.assertLessEqual(len(source.splitlines()), 35)


if __name__ == "__main__":
    unittest.main()
