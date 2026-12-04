# -*- coding: utf-8 -*-
"""10.27-r2 — behavior-preserving attestation-period extraction guard."""
from __future__ import annotations

import inspect
import unittest
from datetime import datetime
from pathlib import Path

import attestation_period
import main

ROOT = Path(__file__).resolve().parents[1]
MAX_MAIN_LINES = 15579

EXTRACTED_NAMES = (
    "parse_attestation_period",
    "format_attestation_period",
)


class ArchitectureExtractionR2Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.27-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r4\n")

    def test_period_logic_is_owned_by_dedicated_module_and_reexported(self):
        main_source = (ROOT / "main.py").read_text("utf-8")
        module_source = inspect.getsource(attestation_period)
        for name in EXTRACTED_NAMES:
            self.assertIs(getattr(main, name), getattr(attestation_period, name))
            self.assertNotIn("def %s(" % name, main_source)
            self.assertIn("def %s(" % name, module_source)
        self.assertNotIn("tkinter", module_source)
        self.assertNotIn("import main", module_source)

    def test_main_no_growth_budget_is_tightened_after_r2_extraction(self):
        current_lines = len((ROOT / "main.py").read_text("utf-8").splitlines())
        self.assertLessEqual(current_lines, MAX_MAIN_LINES)

    def test_existing_period_behavior_contract_still_matches(self):
        expected = datetime(2026, 9, 9, 19, 40)
        for raw in (
            "19:40 09.09.2026",
            "09.09.2026 19:40",
            "2026-09-09 19:40",
        ):
            self.assertEqual(main.parse_attestation_period(raw), expected)
        self.assertEqual(
            main.parse_attestation_period("09.09.2026"),
            datetime(2026, 9, 9),
        )
        self.assertEqual(
            main.parse_attestation_period("2026-09-09"),
            datetime(2026, 9, 9),
        )
        self.assertIsNone(main.parse_attestation_period(""))
        self.assertIsNone(main.parse_attestation_period("not-a-date"))
        self.assertEqual(
            main.format_attestation_period(expected),
            "19:40 09.09.2026",
        )


if __name__ == "__main__":
    unittest.main()
