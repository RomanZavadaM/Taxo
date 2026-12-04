# -*- coding: utf-8 -*-
import inspect
import unittest

import main
import route_schedule


class RouteScheduleArchitectureR3Tests(unittest.TestCase):
    def test_main_reexports_extracted_helpers(self):
        self.assertIs(main.time_to_minutes, route_schedule.time_to_minutes)
        self.assertIs(main.parse_hhmm, route_schedule.parse_hhmm)
        self.assertIs(main.parse_route_schedule_text, route_schedule.parse_route_schedule_text)
        self.assertIs(main.route_schedule_to_text, route_schedule.route_schedule_to_text)
        self.assertEqual(main.ROUTE_POINT_TYPES, route_schedule.ROUTE_POINT_TYPES)

    def test_helpers_are_no_longer_defined_in_main(self):
        source = inspect.getsource(main)
        self.assertNotIn("def time_to_minutes(value):", source)
        self.assertNotIn("def parse_hhmm(value):", source)
        self.assertNotIn("def parse_route_schedule_text(", source)
        self.assertNotIn("def route_schedule_to_text(", source)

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

        text = route_schedule.route_schedule_to_text(rows)
        reparsed = route_schedule.parse_route_schedule_text(text, 0)
        self.assertEqual(reparsed, rows)

    def test_time_validation_contract_is_unchanged(self):
        self.assertEqual(route_schedule.time_to_minutes("23:59"), 1439)
        with self.assertRaisesRegex(ValueError, "Невірний час"):
            route_schedule.time_to_minutes("24:00")


if __name__ == "__main__":
    unittest.main()
