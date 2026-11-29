# -*- coding: utf-8 -*-
"""Taxo 10.26-r3 — driver-first TCC assignment from the selected vehicle."""
from __future__ import annotations

from datetime import date

import military_transport_2026 as mt
import military_transport_statement_ui as statement_ui
from v1083_features import _selected_vehicle_id

APP_VERSION = "10.26-r3"


def _open_vehicle_tcc_driver_binding(app, core):
    vehicle_id = _selected_vehicle_id(app)
    if vehicle_id is None:
        core.messagebox.showinfo(
            "Водій для ТЦК",
            "Спочатку виберіть автобус / транспортний засіб у списку.",
            parent=app,
        )
        return False

    report_day = mt.next_reporting_deadline(date.today()).isoformat()
    return statement_ui.open_vehicle_tcc_worker_assignments(
        core,
        app,
        vehicle_id,
        report_day=report_day,
        on_change=lambda: None,
    )


def _upgrade_vehicle_tcc_button(app, core):
    button = getattr(app, "_taxo_v1026_r1_tcc_workers_button", None)
    if button is None:
        return
    try:
        button.configure(
            text="Водій для ТЦК…",
            command=lambda: _open_vehicle_tcc_driver_binding(app, core),
        )
    except Exception:
        return
    try:
        from v1081_features import _layout_toolbar
        _layout_toolbar(app)
    except Exception:
        pass


def install(core, base_app):
    if getattr(core, "_TAXO_1026_R3_INSTALLED", False):
        return core.App
    core.APP_VERSION = APP_VERSION

    class Taxo1026R3App(base_app):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            core.APP_VERSION = APP_VERSION
            try:
                self.title("Taxo %s — Працівники, графіки та шляхівки" % APP_VERSION)
            except Exception:
                pass
            self.after_idle(lambda: _upgrade_vehicle_tcc_button(self, core))

    Taxo1026R3App.__name__ = "App"
    Taxo1026R3App.__qualname__ = "App"
    core._TAXO_1026_R3_INSTALLED = True
    core.App = Taxo1026R3App
    return Taxo1026R3App
