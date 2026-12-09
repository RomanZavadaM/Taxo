import sys
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SRC_TAXO = ROOT / "src" / "taxo"
if str(SRC_TAXO) not in sys.path:
    sys.path.insert(0, str(SRC_TAXO))

import ui_input_values


class _Variable:
    def __init__(self, value=""):
        self.value = value

    def get(self):
        return self.value

    def set(self, value):
        self.value = value


class UiInputValuesContractTests(unittest.TestCase):
    def test_release_boundary_is_r7_full_and_r1_stable(self):
        import main
        self.assertEqual(main.APP_VERSION, "10.29-r7")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.29-r7\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.29-r7\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.29-r1\n")

    def test_extract_date_preserves_supported_inputs(self):
        self.assertEqual(ui_input_values._extract_date_from_ui("03.10.2026"), date(2026, 10, 3))
        self.assertEqual(ui_input_values._extract_date_from_ui("2026-10-03"), date(2026, 10, 3))
        self.assertEqual(
            ui_input_values._extract_date_from_ui("08:15 03.10.2026"),
            date(2026, 10, 3),
        )

    def test_extract_date_invalid_value_falls_back_to_today(self):
        before = date.today()
        actual = ui_input_values._extract_date_from_ui("not-a-date")
        after = date.today()
        self.assertIn(actual, {before, after})

    def test_apply_date_keeps_existing_time_prefix(self):
        variable = _Variable("08:15 01.01.2026")
        ui_input_values._apply_date_to_ui(variable, date(2026, 10, 3))
        self.assertEqual(variable.get(), "08:15 03.10.2026")

    def test_apply_date_sets_plain_date_when_field_has_no_time(self):
        variable = _Variable("01.01.2026")
        ui_input_values._apply_date_to_ui(variable, date(2026, 10, 3))
        self.assertEqual(variable.get(), "03.10.2026")

    def test_shortcuts_preserve_latin_and_ukrainian_layout_aliases(self):
        self.assertEqual(ui_input_values.ctrl_shortcut_action("c"), "copy")
        self.assertEqual(ui_input_values.ctrl_shortcut_action("с"), "copy")
        self.assertEqual(ui_input_values.ctrl_shortcut_action("м"), "paste")
        self.assertEqual(ui_input_values.ctrl_shortcut_action("ф"), "select_all")
        self.assertEqual(ui_input_values.ctrl_shortcut_action("я"), "undo")
        self.assertEqual(ui_input_values.ctrl_shortcut_action("н"), "redo")

    def test_windows_physical_keycode_fallback_is_preserved(self):
        with patch.object(ui_input_values.sys, "platform", "win32"):
            self.assertEqual(ui_input_values.ctrl_shortcut_action("?", 67), "copy")
            self.assertEqual(ui_input_values.ctrl_shortcut_action("?", 90), "undo")

    def test_main_reexports_helpers_without_owning_implementations(self):
        source = (ROOT / "main.py").read_text(encoding="utf-8")
        self.assertIn("from ui_input_values import (", source)
        self.assertNotIn("def _extract_date_from_ui(", source)
        self.assertNotIn("def _apply_date_to_ui(", source)
        self.assertNotIn("def ctrl_shortcut_action(", source)

    def test_module_remains_small_and_runtime_independent(self):
        source = (SRC_TAXO / "ui_input_values.py").read_text(encoding="utf-8")
        self.assertNotIn("import tkinter", source)
        self.assertNotIn("import main", source)
        self.assertNotIn("sqlite", source.lower())
        self.assertLessEqual(len(source.splitlines()), 70)


if __name__ == "__main__":
    unittest.main()
