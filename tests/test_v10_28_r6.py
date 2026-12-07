from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "main.py").read_text("utf-8")
PERSONNEL = (ROOT / "src" / "taxo" / "personnel_v91.py").read_text("utf-8")
REGISTRY = (ROOT / "src" / "taxo" / "function_registry.py").read_text("utf-8")
VERSION = (ROOT / "VERSION.txt").read_text("utf-8").strip()
FULL_CURRENT = (ROOT / ".release" / "full-current").read_text("utf-8").strip()
STABLE_CURRENT = (ROOT / ".release" / "stable-current").read_text("utf-8").strip()


class TestTaxo1028R6PersonnelNavigation(unittest.TestCase):
    def test_revision_identity_is_r6_or_newer(self):
        self.assertIn(VERSION, ("Version: 10.28-r6", "Version: 10.28-r7", "Version: 10.28-r8", "Version: 10.28-r10"))
        self.assertTrue(
            'APP_VERSION = "10.28-r6"' in MAIN
            or 'APP_VERSION = "10.28-r7"' in MAIN
            or 'APP_VERSION = "10.28-r8"' in MAIN
            or 'APP_VERSION = "10.28-r10"' in MAIN
        )
        self.assertIn(FULL_CURRENT, ("10.28-r6", "10.28-r7", "10.28-r8", "10.28-r10"))
        self.assertEqual(STABLE_CURRENT, "10.28-r3")

    def test_visible_shell_keeps_direct_personnel_related_routes(self):
        for marker in (
            'add_nav("Табель обліку","calendar",self.tab_work)',
            'add_nav("Графіки","chart",self.tab_schedule)',
            'add_nav("Звіти","chart",command=self.show_reports_home)',
        ):
            self.assertIn(marker, MAIN)
        self.assertNotIn("duplicate_button.pack_forget()", PERSONNEL)
        self.assertNotIn("duplicate_button.destroy()", PERSONNEL)

    def test_personnel_has_explicit_local_navigation(self):
        for label in ("Реєстр", "Планування", "Табель", "Звіти"):
            self.assertRegex(
                PERSONNEL,
                rf'\("{re.escape(label)}", self\.[a-zA-Z0-9_]+\)'
            )
        self.assertIn("def show_personnel_timesheet_page(self):", PERSONNEL)
        self.assertIn("def show_reports_home(self):", PERSONNEL)

    def test_driver_schedule_and_reports_keep_expected_active_routes(self):
        driver_schedule = PERSONNEL.split(
            "def show_personnel_driver_schedule(self):", 1
        )[1].split("def show_dispatch_month_planner(self):", 1)[0]
        self.assertIn('self._nav_active_override="Працівники"', driver_schedule)
        reports = PERSONNEL.split("def show_reports_home(self):", 1)[1].split(
            "def _build_personnel_section(self):", 1
        )[0]
        self.assertIn('"Звіти"', reports)

    def test_legacy_core_routes_still_exist_for_compatibility(self):
        for marker in (
            'add_nav("Табель обліку","calendar",self.tab_work)',
            'add_nav("Графіки","chart",self.tab_schedule)',
            'add_nav("Звіти","chart",command=self.show_reports_home)',
        ):
            self.assertIn(marker, MAIN)
        self.assertIn("self.tab_work", MAIN)
        self.assertIn("self.tab_schedule", MAIN)

    def test_function_registry_protects_direct_top_level_paths(self):
        self.assertIn(
            'FunctionRoute("drivers.report_selection", "Графіки"',
            REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("timesheet.plan_to_fact", "Табель обліку"',
            REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("reports.home", "Ліве меню", "Звіти"',
            REGISTRY,
        )


if __name__ == "__main__":
    unittest.main()
