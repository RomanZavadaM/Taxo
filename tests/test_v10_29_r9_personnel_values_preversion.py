# -*- coding: utf-8 -*-
"""10.29-r9 pre-version guard for behavior-preserving driver employment helper extraction."""
import inspect
import unittest
from datetime import date
from pathlib import Path

import main
import personnel_values

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 14943


class PersonnelValuesArchitectureR9PreVersionTests(unittest.TestCase):
    def test_product_identity_stays_r8_until_candidate_step(self):
        self.assertEqual(main.APP_VERSION, "10.29-r8")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r8\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r8\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r8\n")

    def test_main_reexports_helper_without_owning_implementation(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(personnel_values)
        self.assertIs(main.driver_employment_start, personnel_values.driver_employment_start)
        self.assertNotIn("def driver_employment_start(", main_source)
        self.assertIn("def driver_employment_start(", module_source)

    def test_driver_employment_start_contract_is_unchanged(self):
        self.assertEqual(
            personnel_values.driver_employment_start({"employment_date": "2026-02-10"}),
            date(2026, 2, 10),
        )
        self.assertIsNone(personnel_values.driver_employment_start({"employment_date": ""}))
        self.assertIsNone(personnel_values.driver_employment_start({"employment_date": "not-a-date"}))
        self.assertIsNone(personnel_values.driver_employment_start({}))
        self.assertIsNone(personnel_values.driver_employment_start(None))

    def test_existing_driver_employed_on_path_uses_reexported_helper(self):
        driver = {
            "employment_date": "2026-02-10",
            "driver_end_date": "",
            "active": 1,
            "role_mode": "driver",
        }
        self.assertFalse(main.driver_employed_on(driver, date(2026, 2, 9)))
        self.assertTrue(main.driver_employed_on(driver, date(2026, 2, 10)))

    def test_personnel_values_module_remains_runtime_independent(self):
        source = inspect.getsource(personnel_values)
        self.assertNotIn("tkinter", source)
        self.assertNotIn("import main", source)
        self.assertNotIn(".execute(", source)
        self.assertNotIn("import workspace", source)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        self.assertLessEqual(
            len((ROOT / "main.py").read_text("utf-8").splitlines()),
            MAX_MAIN_LINES,
        )


if __name__ == "__main__":
    unittest.main()
