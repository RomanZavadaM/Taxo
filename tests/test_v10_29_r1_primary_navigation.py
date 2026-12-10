# -*- coding: utf-8 -*-
"""10.29-r1 — direct main-navigation restoration guard."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "main.py").read_text("utf-8")
PERSONNEL = (ROOT / "src" / "taxo" / "personnel_v91.py").read_text("utf-8")
REGISTRY = (ROOT / "src" / "taxo" / "function_registry.py").read_text("utf-8")


class PrimaryNavigationRestoreR1Tests(unittest.TestCase):
    def test_preversion_or_candidate_identity(self):
        self.assertIn(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            ("Version: 10.28-r10\n", "Version: 10.29-r8\n"),
        )
        self.assertTrue(
            'APP_VERSION = "10.28-r10"' in MAIN
            or 'APP_VERSION = "10.29-r8"' in MAIN
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.29-r8\n",
        )

    def test_sidebar_keeps_direct_timesheet_schedule_and_reports(self):
        for marker in (
            'add_nav("Табель обліку","calendar",self.tab_work)',
            'add_nav("Графіки","chart",self.tab_schedule)',
            'add_nav("Звіти","chart",command=self.show_reports_home)',
        ):
            self.assertIn(marker, MAIN)
        self.assertNotIn("duplicate_button.pack_forget()", PERSONNEL)
        self.assertNotIn("duplicate_button.destroy()", PERSONNEL)

    def test_sections_menu_keeps_timesheet_and_driver_schedule(self):
        for marker in (
            '("Табель", self.tab_work)',
            '("Графік водіїв", self.tab_schedule)',
        ):
            self.assertIn(marker, MAIN)
        self.assertNotIn(
            'if label in ("Працівники", "Табель", "Графік водіїв"):',
            PERSONNEL,
        )
        self.assertIn(
            'if sections.entrycget(item_index, "label") == "Працівники":',
            PERSONNEL,
        )

    def test_reports_route_highlights_reports_entry(self):
        reports = PERSONNEL.split("def show_reports_home(self):", 1)[1].split(
            "def _build_personnel_section(self):", 1
        )[0]
        self.assertIn('"Звіти"', reports)

    def test_function_registry_protects_direct_routes(self):
        for marker in (
            'FunctionRoute("drivers.report_selection", "Графіки"',
            'FunctionRoute("timesheet.plan_to_fact", "Табель обліку"',
            'FunctionRoute("reports.home", "Ліве меню", "Звіти"',
        ):
            self.assertIn(marker, REGISTRY)


if __name__ == "__main__":
    unittest.main()
