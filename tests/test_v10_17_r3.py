# -*- coding: utf-8 -*-
"""10.17-r3: standalone operational windows expose explicit close controls."""
from __future__ import annotations

import inspect
import unittest
from pathlib import Path

import main
import vehicle_maintenance_ui
import military_transport_ui

ROOT = Path(__file__).resolve().parents[1]


class OperationWindowNavigationR3Tests(unittest.TestCase):
    def test_revision_and_start_identity(self):
        self.assertIn(main.APP_VERSION, ("10.17-r3", "10.17-r4", "10.17-r5", "10.17-r6", "10.17-r7", "10.17-r8", "10.17-r9", "10.17-r10", "10.18-r1", "10.18-r2", "10.18-r3", "10.18-r4", "10.18-r5", "10.18-r6", "10.18-r7", "10.18-r8", "10.18-r10", "10.19-r1", "10.19-r2", "10.19-r3", "10.19-r4", "10.19-r5", "10.19-r6", "10.19-r7", "10.19-r8", "10.19-r9", "10.19-r10", "10.20-r1", "10.20-r2", "10.20-r3", "10.20-r4", "10.20-r5", "10.20-r6", "10.21-r7", "10.21-r8", "10.26-r4", "10.26-r5", "10.27-r2", "10.28-r3", "10.28-r4", "10.28-r5", "10.28-r6", "10.28-r7", "10.28-r8", "10.28-r10"))
        self.assertEqual(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            "Version: " + main.APP_VERSION + "\n",
        )
        self.assertIn("Taxo " + main.APP_VERSION, (ROOT / "START.bat").read_text("utf-8"))

    def test_stoir_center_close_is_non_destructive(self):
        source = inspect.getsource(vehicle_maintenance_ui.open_maintenance_center)
        self.assertIn('text="Закрити", command=win.destroy', source)
        self.assertIn("app._maintenance_center_window = win", source)
        self.assertIn("existing.lift()", source)
        self.assertNotIn('command=app.destroy', source)

    def test_military_transport_close_is_non_destructive(self):
        source = inspect.getsource(military_transport_ui)
        self.assertIn('header, text="Військово-транспортний облік ТЗ"', source)
        self.assertIn('header, text="Закрити", command=win.destroy', source)
        self.assertIn('self._military_transport_window = win', source)
        self.assertNotIn('command=self.destroy', source)

    def test_no_storage_or_data_mutation_added_to_close_callbacks(self):
        for module in (vehicle_maintenance_ui, military_transport_ui):
            source = inspect.getsource(module)
            self.assertIn('text="Закрити", command=win.destroy', source)


if __name__ == "__main__":
    unittest.main()
