# -*- coding: utf-8 -*-
"""r7 pre-version: vehicle document report filenames encode filter scope."""

from __future__ import annotations

import unittest
from datetime import date
from pathlib import Path

from vehicle_document_report_filename import vehicle_document_report_filename

ROOT = Path(__file__).resolve().parents[1]


class VehicleDocumentReportFilenameScopeTests(unittest.TestCase):
    def test_all_filter_combinations_have_distinct_readable_names(self):
        day = date(2026, 12, 3)
        names = {
            vehicle_document_report_filename(day, active, issues, "pdf")
            for active in (False, True)
            for issues in (False, True)
        }
        self.assertEqual(len(names), 4)
        self.assertIn(
            "Стан_документів_авто_2026-12-03_в-експлуатації_проблемні-та-попередження.pdf",
            names,
        )
        self.assertIn(
            "Стан_документів_авто_2026-12-03_усі-авто_усі-стани.pdf",
            names,
        )

    def test_extension_is_normalized_and_limited(self):
        day = date(2026, 12, 3)
        self.assertTrue(
            vehicle_document_report_filename(day, True, False, ".XLSX").endswith(".xlsx")
        )
        with self.assertRaises(ValueError):
            vehicle_document_report_filename(day, True, False, "docx")

    def test_ui_uses_helper_instead_of_one_generic_name(self):
        source = (ROOT / "src/taxo/vehicle_documents_report_ui.py").read_text("utf-8")
        self.assertIn("vehicle_document_report_filename(", source)
        self.assertNotIn('f"Стан_документів_авто_{target.isoformat()}{suffix}"', source)

    def test_start_package_requires_helper(self):
        start = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn("vehicle_document_report_filename.py", start)


if __name__ == "__main__":
    unittest.main()
