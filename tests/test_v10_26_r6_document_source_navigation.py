# -*- coding: utf-8 -*-
"""10.26-r7 — exact source navigation from the unified document catalog."""
from pathlib import Path
import inspect
import unittest

import document_catalog_ui
import correspondence_feature
import correspondence_ui
import vehicle_documents_ui
import vehicle_registry_ui
import v1053_features
import main


ROOT = Path(__file__).resolve().parents[1]


class _Host:
    def __init__(self):
        self.calls = []

    def open_correspondence_center(self, correspondence_id=None):
        self.calls.append(("correspondence", correspondence_id))

    def open_employee_document_register(self, document_id=None):
        self.calls.append(("employee", document_id))

    def open_vehicle_documents_by_id(self, vehicle_id, document_id=None):
        self.calls.append(("vehicle", vehicle_id, document_id))


class DocumentSourceNavigationR6Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_marker(self):
        self.assertEqual(main.APP_VERSION, "10.28-r9")
        self.assertEqual(
            (ROOT / "VERSION.txt").read_text("utf-8"),
            "Version: 10.28-r8\n",
            "Version: 10.28-r9\n",
        )
        self.assertIn("Taxo 10.28-r9 - START", (ROOT / "START.bat").read_text("utf-8"))
        self.assertEqual(
            (ROOT / ".release" / "stable-current").read_text("utf-8"),
            "10.28-r3\n",
        )
        self.assertEqual(
            (ROOT / ".release" / "full-current").read_text("utf-8"),
            "10.28-r8\n",
        )

    def test_generic_source_callback_passes_stable_ids_without_guessing(self):
        host = _Host()
        rows = (
            {
                "source_callback": "open_correspondence_center",
                "source_callback_args": ("corr-123",),
            },
            {
                "source_callback": "open_employee_document_register",
                "source_callback_args": (77,),
            },
            {
                "source_callback": "open_vehicle_documents_by_id",
                "source_callback_args": (12, 88),
            },
        )
        for row in rows:
            self.assertTrue(document_catalog_ui._invoke_source_callback(row, host))
        self.assertEqual(
            host.calls,
            [
                ("correspondence", "corr-123"),
                ("employee", 77),
                ("vehicle", 12, 88),
            ],
        )

    def test_correspondence_owner_can_focus_exact_letter(self):
        wrapper = inspect.getsource(correspondence_feature.install)
        ui = inspect.getsource(correspondence_ui.open_correspondence_center)
        self.assertIn("correspondence_id=None", wrapper)
        self.assertIn("focus_id=correspondence_id", wrapper)
        self.assertIn("_taxo_focus_correspondence", ui)
        self.assertIn("tree.selection_set(identity)", ui)

    def test_employee_register_can_focus_exact_document_including_archive(self):
        source = inspect.getsource(v1053_features.install)
        self.assertIn("focus_document_id=None", source)
        self.assertIn("_taxo_focus_employee_document", source)
        self.assertIn("archived_var.set(True)", source)
        self.assertIn("tree.selection_set(iid)", source)

    def test_vehicle_document_window_can_focus_exact_document(self):
        source = inspect.getsource(vehicle_documents_ui.VehicleDocumentsWindow)
        registry = inspect.getsource(vehicle_registry_ui.open_vehicle_documents_by_id)
        self.assertIn("focus_document_id=None", source)
        self.assertIn("def focus_document(self, document_id)", source)
        self.assertIn("self.show_archived.set(True)", source)
        self.assertIn("focus_document_id=document_id", registry)

    def test_operations_catalog_passes_the_real_app_as_source_owner(self):
        source = (ROOT / "src" / "taxo" / "operations_orders_ui.py").read_text("utf-8")
        self.assertIn("source_host=app", source)


if __name__ == "__main__":
    unittest.main()
