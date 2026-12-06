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

    def test_sections_menu_has_one_canonical_personnel_route(self):
        self.assertIn(
            'if label in ("Працівники", "Табель", "Графік водіїв"):',
            PERSONNEL,
        )
        self.assertIn(
            'label="Працівники",\n                        accelerator="Alt+2",\n                        command=self.show_personnel_overview,',
            PERSONNEL,
        )
        self.assertNotIn(
            'sections.insert_command(1, label="Персонал"',
            PERSONNEL,
        )

    def test_sidebar_r6_contract_remains_intact(self):
        self.assertIn('for duplicate_label, duplicate_tab in (', PERSONNEL)
        for label in ("Табель обліку", "Графіки", "Звіти"):
            self.assertIn(f'("{label}"', PERSONNEL)
        self.assertIn("duplicate_button.destroy()", PERSONNEL)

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

    def test_function_registry_still_points_to_personnel_paths(self):
        self.assertIn(
            'FunctionRoute("drivers.report_selection", "Працівники → Планування → Графік водіїв"',
            FUNCTION_REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("timesheet.plan_to_fact", "Працівники → Табель"',
            FUNCTION_REGISTRY,
        )
        self.assertIn(
            'FunctionRoute("reports.home", "Працівники", "Звіти"',
            FUNCTION_REGISTRY,
        )


if __name__ == "__main__":
    unittest.main()
