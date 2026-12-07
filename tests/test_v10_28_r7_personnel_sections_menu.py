from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAIN = (ROOT / "main.py").read_text("utf-8")
PERSONNEL = (ROOT / "src" / "taxo" / "personnel_v91.py").read_text("utf-8")
FUNCTION_REGISTRY = (ROOT / "src" / "taxo" / "function_registry.py").read_text("utf-8")


class TestTaxo1028R7PersonnelSectionsMenu(unittest.TestCase):
    def test_revision_identity_is_r7_or_newer(self):
        self.assertIn(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            ("Version: 10.28-r7\n", "Version: 10.28-r10\n"),
        )
        self.assertTrue(
            'APP_VERSION = "10.28-r7"' in MAIN
            or 'APP_VERSION = "10.28-r10"' in MAIN
            or 'APP_VERSION = "10.28-r10"' in MAIN
        )
        self.assertIn(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            ("10.28-r7\n", "10.28-r8\n", "10.28-r10\n"),
        )
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )

    def test_sections_menu_keeps_direct_timesheet_and_schedule_routes(self):
        self.assertNotIn(
            'if label in ("Працівники", "Табель", "Графік водіїв"):',
            PERSONNEL,
        )
        self.assertIn(
            'if sections.entrycget(item_index, "label") == "Працівники":',
            PERSONNEL,
        )
        self.assertIn(
            'command=self.show_personnel_overview,',
            PERSONNEL,
        )
        for marker in (
            '("Табель", self.tab_work)',
            '("Графік водіїв", self.tab_schedule)',
        ):
            self.assertIn(marker, MAIN)

    def test_sidebar_direct_routes_are_not_destroyed(self):
        self.assertNotIn('for duplicate_label, duplicate_tab in (', PERSONNEL)
        self.assertNotIn("duplicate_button.destroy()", PERSONNEL)
        for marker in (
            'add_nav("Табель обліку","calendar",self.tab_work)',
            'add_nav("Графіки","chart",self.tab_schedule)',
            'add_nav("Звіти","chart",command=self.show_reports_home)',
        ):
            self.assertIn(marker, MAIN)

    def test_legacy_and_service_routes_are_not_deleted(self):
        for marker in (
            'service_menu.add_command(label="Графік водіїв"',
            'service_menu.add_command(label="Табель персоналу"',
            'self.tab_work',
            'self.tab_schedule',
        ):
            self.assertIn(marker, MAIN)
        self.assertIn("def show_personnel_driver_schedule(self):", PERSONNEL)
        self.assertIn("def show_employee_timesheet(self):", MAIN)

    def test_function_registry_points_to_restored_direct_paths(self):
        self.assertIn(
            'FunctionRoute("drivers.report_selection", "Графіки"',
            FUNCTION_REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("timesheet.plan_to_fact", "Табель обліку"',
            FUNCTION_REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("reports.home", "Ліве меню", "Звіти"',
            FUNCTION_REGISTRY,
        )


if __name__ == "__main__":
    unittest.main()
