# -*- coding: utf-8 -*-
"""10.26-r10 — behavior-preserving main.py extraction guard."""
from __future__ import annotations

import inspect
import unittest
from pathlib import Path

import main
import waybill_odometer

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15617

EXTRACTED_NAMES = (
    "parse_optional_odometer",
    "parse_optional_route_distance",
    "planned_odometer_end",
    "odometer_display",
    "waybill_mileage_display",
    "odometer_consistency_warnings",
    "save_waybill_odometer_readings",
    "get_waybill_odometer_readings",
)


class ArchitectureExtractionR10Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.26-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.26-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.26-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.26-r4\n")

    def test_odometer_logic_is_owned_by_dedicated_module_and_reexported(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(waybill_odometer)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(waybill_odometer, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)

    def test_main_no_growth_budget_is_locked_to_r10_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_existing_behavior_contract_still_matches(self):
        self.assertIsNone(main.parse_optional_odometer(""))
        self.assertEqual(main.parse_optional_odometer("123 456"), 123456)
        self.assertIsNone(main.parse_optional_route_distance(""))
        self.assertEqual(main.parse_optional_route_distance("1 275"), 1275)
        self.assertEqual(main.planned_odometer_end(120000, 275), 120275)
        self.assertEqual(
            main.waybill_mileage_display(120000, 120275, 275),
            "120 000 → 120 275 (+275 км); план 275 км",
        )


if __name__ == "__main__":
    unittest.main()
