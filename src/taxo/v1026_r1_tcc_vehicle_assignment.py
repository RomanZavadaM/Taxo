# -*- coding: utf-8 -*-
"""Taxo 10.26-r1 — direct TCC employee assignment from the selected vehicle."""
from __future__ import annotations

from datetime import date

import military_transport_statement_ui as statement_ui
from v1083_features import _selected_vehicle_id

APP_VERSION = "10.26-r1"


def _open_vehicle_tcc_workers(app, core):
    vehicle_id = _selected_vehicle_id(app)
    if vehicle_id is None:
        core.messagebox.showinfo(
            "Працівники для ТЦК",
            "Спочатку виберіть транспортний засіб у списку.",
            parent=app,
        )
        return False
    return statement_ui.open_vehicle_tcc_worker_assignments(
        core,
        app,
        vehicle_id,
        report_day=date.today().isoformat(),
        on_change=lambda: None,
    )


def _install_vehicle_tcc_workers_button(app, core):
    frame = getattr(app, "vehicle_core_toolbar", None)
    if frame is None or getattr(app, "_taxo_v1026_r1_tcc_workers_button", None) is not None:
        return
    button = core.ttk.Button(
        frame,
        text="Працівники для ТЦК…",
        command=lambda: _open_vehicle_tcc_workers(app, core),
    )
    existing = list(getattr(app, "vehicle_core_action_buttons", ()))
    existing.append(button)
    app.vehicle_core_action_buttons = tuple(existing)
    app._taxo_v1026_r1_tcc_workers_button = button

    # The vehicle toolbar already has a small-screen wrapping layout.  Reuse it
    # so this additional action cannot hide existing controls at 900×600.
    try:
        from v1081_features import _layout_toolbar
        _layout_toolbar(app)
    except Exception:
        button.grid(row=0, column=len(existing) - 1, padx=4, pady=2, sticky="w")


def install(core, base_app):
    if getattr(core, "_TAXO_1026_R1_INSTALLED", False):
        return core.App
    core.APP_VERSION = APP_VERSION

    class Taxo1026R1App(base_app):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            core.APP_VERSION = APP_VERSION
            try:
                self.title("Taxo %s — Працівники, графіки та шляхівки" % APP_VERSION)
            except Exception:
                pass
            self.after_idle(lambda: _install_vehicle_tcc_workers_button(self, core))

    Taxo1026R1App.__name__ = "App"
    Taxo1026R1App.__qualname__ = "App"
    core._TAXO_1026_R1_INSTALLED = True
    core.App = Taxo1026R1App
    return Taxo1026R1App
