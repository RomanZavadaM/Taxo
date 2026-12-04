# -*- coding: utf-8 -*-
"""10.27-r10 — narrow-window guard for order participants / vehicles."""
from pathlib import Path
import unittest

import main

ROOT = Path(__file__).resolve().parents[1]


class OrderEntitySmallWindowR6Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.27-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r4\n")

    def test_ui_owner_contains_dynamic_wrap_guards(self):
        source = (ROOT / "src" / "taxo" / "order_entities_ui.py").read_text("utf-8")
        self.assertIn("def adjust_picker_wrap(event):", source)
        self.assertIn("picker_hint.configure(wraplength=max(220,event.width-28))", source)
        self.assertIn("def adjust_edit_wrap(event):", source)
        self.assertIn("identity_hint.configure(wraplength=max(180,event.width-28))", source)


if __name__ == "__main__":
    unittest.main()
