# -*- coding: utf-8 -*-
"""Taxo 10.26-r9 — repair-request documents and exact request navigation."""
from __future__ import annotations

import stoir_request_documents
import vehicle_maintenance_ui


def install(core, base_app):
    stoir_request_documents.ensure_schema(core)

    class Taxo1026R9App(base_app):
        def open_vehicle_maintenance(
            self, vehicle_id=None, event_id=None, request_id=None
        ):
            return vehicle_maintenance_ui.open_maintenance_center(
                self,
                core,
                focus_vehicle_id=vehicle_id,
                focus_event_id=event_id,
                focus_request_id=request_id,
            )

    Taxo1026R9App.__name__ = "App"
    Taxo1026R9App.__qualname__ = "App"
    core.App = Taxo1026R9App
    return Taxo1026R9App
