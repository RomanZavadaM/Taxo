# -*- coding: utf-8 -*-
"""10.26-r4 regression: TCC employee assignment is reachable from vehicle context."""
from __future__ import annotations

import inspect
import unittest
from pathlib import Path

import military_transport_statement_ui as statement_ui
import v1026_r1_tcc_vehicle_assignment as r1

ROOT = Path(__file__).resolve().parents[1]


class TccVehicleAssignmentR1Test(unittest.TestCase):
    def test_candidate_identity_and_release_markers(self):
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r10\n")
        self.assertIn('APP_VERSION = "10.27-r10"', (ROOT / "main.py").read_text("utf-8"))
        self.assertIn("Taxo 10.27-r10", (ROOT / "START.bat").read_text("utf-8"))
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r4\n")

    def test_vehicle_toolbar_exposes_tcc_workers_directly(self):
        source = inspect.getsource(r1)
        self.assertIn('text="Працівники для ТЦК…"', source)
        self.assertIn("vehicle_core_toolbar", source)
        self.assertIn("vehicle_core_action_buttons", source)
        self.assertIn("_layout_toolbar(app)", source)
        self.assertIn("open_vehicle_tcc_worker_assignments", source)

    def test_vehicle_entry_does_not_silently_use_operational_driver(self):
        source = inspect.getsource(r1._open_vehicle_tcc_workers)
        self.assertNotIn("active_driver_assignments", source)
        self.assertNotIn("add_worker_link", source)
        self.assertIn("date.today().isoformat()", source)

    def test_public_dialog_is_the_same_explicit_assignment_store(self):
        source = inspect.getsource(statement_ui.open_vehicle_tcc_worker_assignments)
        self.assertIn("_worker_assignment_dialog", source)
        self.assertIn("SELECT id,name,plate FROM vehicles", source)
        self.assertNotIn("active_driver_assignments", source)
        self.assertNotIn("add_worker_link", source)
        dialog = inspect.getsource(statement_ui._worker_assignment_dialog)
        self.assertIn("Взяти робоче закріплення", dialog)
        self.assertIn("Це окреме закріплення", dialog)
        self.assertIn("mt.worker_links_for_vehicle", dialog)

    def test_feature_layer_is_registered_last(self):
        source = (ROOT / "src" / "taxo" / "feature_layers.py").read_text("utf-8")
        marker = 'FeatureLayer("v1026-r1-tcc-vehicle-assignment"'
        self.assertIn(marker, source)
        self.assertGreater(
            source.index(marker),
            source.index('FeatureLayer("v1024-r3-correspondence-ui"'),
        )


if __name__ == "__main__":
    unittest.main()
