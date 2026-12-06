# -*- coding: utf-8 -*-
"""10.28-r3 — behavior-preserving route-schedule extraction guard."""
import inspect
import unittest
from pathlib import Path

import main
import route_schedule

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15473

EXTRACTED_NAMES = (
    "time_to_minutes",
    "parse_hhmm",
    "parse_route_schedule_text",
    "route_schedule_to_text",
)


class RouteScheduleArchitectureR3Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.28-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.28-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.28-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.28-r3\n")

    def test_main_reexports_extracted_helpers(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(route_schedule)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(route_schedule, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertEqual(main.ROUTE_POINT_TYPES, route_schedule.ROUTE_POINT_TYPES)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)

    def test_helpers_are_no_longer_defined_in_main(self):
        source = inspect.getsource(main)
        self.assertNotIn("def time_to_minutes(value):", source)
        self.assertNotIn("def parse_hhmm(value):", source)
        self.assertNotIn("def parse_route_schedule_text(", source)
        self.assertNotIn("def route_schedule_to_text(", source)

    def test_main_no_growth_budget_is_tightened_after_r3_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_start_preflight_requires_extracted_module(self):
        start_source = (ROOT / "START.bat").read_text("utf-8")
        self.assertIn('src\\taxo\\route_schedule.py', start_source)

    def test_midnight_inference_and_round_trip_behavior(self):
        rows = route_schedule.parse_route_schedule_text(
            "Львів АС\t22:40\nСтрий АС\t23:55\nУжгород АС\t05:35",
            0,
        )
        self.assertEqual(rows[0]["arrival_time"], "")
        self.assertEqual(rows[0]["departure_time"], "22:40")
        self.assertEqual(rows[1]["arrival_time"], "23:55")
        self.assertEqual(rows[1]["departure_time"], "23:55")
        self.assertEqual(rows[2]["arrival_day_offset"], 1)
        self.assertEqual(rows[2]["arrival_time"], "05:35")
        self.assertEqual(rows[2]["departure_time"], "")

        text_value = route_schedule.route_schedule_to_text(rows)
        reparsed = route_schedule.parse_route_schedule_text(text_value, 0)
        self.assertEqual(reparsed, rows)

    def test_time_validation_contract_is_unchanged(self):
        self.assertEqual(route_schedule.time_to_minutes("23:59"), 1439)
        with self.assertRaisesRegex(ValueError, "Невірний час"):
            route_schedule.time_to_minutes("24:00")


if __name__ == "__main__":
    unittest.main()
