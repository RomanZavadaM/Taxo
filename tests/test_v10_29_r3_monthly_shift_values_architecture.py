# -*- coding: utf-8 -*-
"""10.29-r3 pre-version guard for behavior-preserving monthly-shift helper extraction."""
import inspect
import unittest
from pathlib import Path

import main
import monthly_shift_values

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15057

EXTRACTED_NAMES = (
    "monthly_shift_report_filename",
    "_monthly_shift_print_cell",
    "_split_month_days_a4",
)


class MonthlyShiftValuesArchitectureR3Tests(unittest.TestCase):
    def test_preversion_identity_stays_r2_until_full_gate(self):
        self.assertEqual(main.APP_VERSION, "10.29-r3")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r3\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r2\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_main_reexports_exact_extracted_helpers(self):
        main_source=(ROOT / "main.py").read_text("utf-8")
        module_source=inspect.getsource(monthly_shift_values)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main,name),getattr(monthly_shift_values,name))
            self.assertNotIn("def %s(" % name,main_source)
            self.assertIn("def %s(" % name,module_source)
        self.assertNotIn("tkinter",module_source)
        self.assertNotIn("import main",module_source)
        self.assertNotIn(".execute(",module_source)
        self.assertNotIn("import workspace",module_source)

    def test_main_no_growth_budget_is_tightened_after_extraction(self):
        self.assertLessEqual(len((ROOT / "main.py").read_text("utf-8").splitlines()),MAX_MAIN_LINES)

    def test_start_preflight_requires_extracted_module(self):
        self.assertIn(r"src\taxo\monthly_shift_values.py",(ROOT / "START.bat").read_text("utf-8"))

    def test_filename_contract_is_unchanged(self):
        self.assertEqual(
            monthly_shift_values.monthly_shift_report_filename(2026,11,"graph"),
            "Графік_змінності_2026-11_усі-водії.pdf",
        )
        self.assertEqual(
            monthly_shift_values.monthly_shift_report_filename(
                2026,11,"graph",[18],"pdf",{18:"Галань Михайло Степанович"}
            ),
            "Графік_змінності_2026-11_Галань-Михайло.pdf",
        )
        a=monthly_shift_values.monthly_shift_report_filename(2026,11,"graph",[3,2],"pdf")
        b=monthly_shift_values.monthly_shift_report_filename(2026,11,"graph",[2,3],"pdf")
        self.assertEqual(a,b)
        with self.assertRaises(ValueError):
            monthly_shift_values.monthly_shift_report_filename(2026,11,"unknown")

    def test_print_cell_contract_is_unchanged(self):
        self.assertEqual(monthly_shift_values._monthly_shift_print_cell(None),"")
        self.assertEqual(monthly_shift_values._monthly_shift_print_cell("В"),"В")
        self.assertEqual(
            monthly_shift_values._monthly_shift_print_cell("06:30\n20:00\n3 част."),
            "06:30\n20:00\n3 част.",
        )

    def test_a4_split_contract_is_unchanged(self):
        self.assertEqual([len(x) for x in monthly_shift_values._split_month_days_a4(range(1,32))],[11,10,10])
        self.assertEqual([len(x) for x in monthly_shift_values._split_month_days_a4(range(1,31))],[10,10,10])
        self.assertEqual([len(x) for x in monthly_shift_values._split_month_days_a4(range(1,29))],[10,9,9])
        self.assertEqual(monthly_shift_values._split_month_days_a4([]),[])


if __name__=="__main__":
    unittest.main()
