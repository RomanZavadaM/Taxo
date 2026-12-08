# -*- coding: utf-8 -*-
"""10.29-r4 pre-version guard for behavior-preserving personnel helper extraction."""
import inspect
import unittest
from datetime import date
from pathlib import Path

import main
import personnel_values

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15041

EXTRACTED_NAMES = (
    "employee_employed_on",
    "employee_name",
)


class PersonnelValuesArchitectureR4Tests(unittest.TestCase):
    def test_candidate_identity_is_r4_while_release_markers_stay_previous(self):
        self.assertEqual(main.APP_VERSION, "10.29-r4")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r4\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r3\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_main_reexports_exact_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(personnel_values)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(personnel_values, name))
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
            r"src\taxo\personnel_values.py",
            (ROOT / "START.bat").read_text("utf-8"),
        )

    def test_employee_employment_date_contract_is_unchanged(self):
        employee = {
            "employment_date": "2026-02-10",
            "dismissal_date": "2026-06-30",
        }
        self.assertFalse(personnel_values.employee_employed_on(employee, date(2026, 2, 9)))
        self.assertTrue(personnel_values.employee_employed_on(employee, date(2026, 2, 10)))
        self.assertTrue(personnel_values.employee_employed_on(employee, "2026-06-30"))
        self.assertFalse(personnel_values.employee_employed_on(employee, date(2026, 7, 1)))

    def test_invalid_or_empty_employment_dates_keep_legacy_open_boundary(self):
        employee = {"employment_date": "", "dismissal_date": "not-a-date"}
        self.assertTrue(personnel_values.employee_employed_on(employee, date(2026, 1, 1)))

    def test_employee_name_contract_is_unchanged(self):
        employee = {
            "last_name": "Галань",
            "first_name": "Михайло",
            "middle_name": "Степанович",
        }
        self.assertEqual(personnel_values.employee_name(employee), "Галань Михайло Степанович")
        employee["middle_name"] = ""
        self.assertEqual(personnel_values.employee_name(employee), "Галань Михайло")


if __name__ == "__main__":
    unittest.main()
