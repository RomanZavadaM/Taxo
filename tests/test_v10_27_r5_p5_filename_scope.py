# -*- coding: utf-8 -*-
"""10.27-r5 — P-5 filenames distinguish employee scope."""
from pathlib import Path
import unittest

import main
from personnel_p5_filename import p5_report_filename


ROOT = Path(__file__).resolve().parents[1]


class P5FilenameScopeR5Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.27-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r4\n")

    def test_active_and_all_employee_reports_do_not_share_filename(self):
        active = p5_report_filename(2026, 11, True, "pdf")
        all_people = p5_report_filename(2026, 11, False, "pdf")
        self.assertEqual(active, "Табель_П5_2026-11_активні-працівники.pdf")
        self.assertEqual(all_people, "Табель_П5_2026-11_усі-працівники.pdf")
        self.assertNotEqual(active, all_people)

    def test_pdf_and_xlsx_keep_same_scope_token(self):
        self.assertEqual(
            p5_report_filename(2026, 1, True, ".xlsx"),
            "Табель_П5_2026-01_активні-працівники.xlsx",
        )
        self.assertEqual(
            p5_report_filename(2026, 1, False, "xlsx"),
            "Табель_П5_2026-01_усі-працівники.xlsx",
        )

    def test_invalid_month_or_extension_is_rejected(self):
        with self.assertRaises(ValueError):
            p5_report_filename(2026, 13, True, "pdf")
        with self.assertRaises(ValueError):
            p5_report_filename(2026, 11, True, "docx")

    def test_personnel_ui_uses_shared_filename_helper(self):
        source = (ROOT / "src" / "taxo" / "personnel_v91.py").read_text("utf-8")
        self.assertIn("from personnel_p5_filename import p5_report_filename", source)
        self.assertIn("filename=p5_report_filename(", source)
        self.assertNotIn('filename=f"Табель_П5_', source)


if __name__ == "__main__":
    unittest.main()
