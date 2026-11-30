# -*- coding: utf-8 -*-
"""Taxo 10.26-r8 — STOIR managed event documents and exact source navigation."""
from __future__ import annotations

import stoir_documents
import vehicle_maintenance_ui


def install(core, base_app):
    stoir_documents.ensure_schema(core)

    class Taxo1026R8App(base_app):
        def open_vehicle_maintenance(self, vehicle_id=None, event_id=None):
            return vehicle_maintenance_ui.open_maintenance_center(
                self,
                core,
                focus_vehicle_id=vehicle_id,
                focus_event_id=event_id,
            )

    Taxo1026R8App.__name__ = "App"
    Taxo1026R8App.__qualname__ = "App"
    core.App = Taxo1026R8App
    return Taxo1026R8App
