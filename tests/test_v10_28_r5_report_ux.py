# -*- coding: utf-8 -*-
"""10.28-r6 — consistent report save UX for Issue #164."""

from pathlib import Path

import main


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def test_candidate_identity_and_stable_boundary():
    assert main.APP_VERSION == "10.28-r6"
    assert read("VERSION.txt") == "Version: 10.28-r6\n"
    assert read(".release/full-current") == "10.28-r5\n"
    assert read(".release/stable-current") == "10.28-r3\n"
    assert "Taxo 10.28-r6" in read("START.bat")


def test_p5_uses_one_format_selector_one_save_and_one_open_last():
    source = read("src/taxo/personnel_v91.py")
    assert 'self.personnel_p5_format = core.tk.StringVar(value="PDF — для друку")' in source
    assert 'core.ttk.Label(b,text="Формат:")' in source
    assert 'values=("PDF — для друку","Excel — для редагування")' in source
    assert 'text="Зберегти…"' in source
    assert 'text="Відкрити останній"' in source
    assert 'Табель П-5 — PDF' not in source
    assert 'Табель П-5 — Excel' not in source
    assert 'Відкрити останній PDF' not in source
    assert 'Відкрити останній Excel' not in source
    assert '"xlsx" if self.personnel_p5_format.get().startswith("Excel") else "pdf"' in source


def test_vehicle_document_report_uses_one_format_selector_and_one_save():
    source = read("src/taxo/vehicle_documents_report_ui.py")
    assert 'report_format = tk.StringVar(value="PDF — для друку")' in source
    assert 'values=("PDF — для друку", "Excel — для редагування")' in source
    assert 'text="Зберегти…"' in source
    assert 'ttk.Button(footer, text="PDF"' not in source
    assert 'ttk.Button(footer, text="Excel"' not in source
    assert '"xlsx" if report_format.get().startswith("Excel") else "pdf"' in source
    # Existing filename scope contract remains the source of the default name.
    assert "vehicle_document_report_filename(" in source


def test_timesheet_report_surfaces_use_format_selector_and_one_save_action():
    source = read("main.py")
    assert 'selected_report_kind=tk.StringVar(value="PDF — для друку")' in source
    assert 'self.work_report_format=tk.StringVar(value="PDF — для друку")' in source
    assert source.count('values=("PDF — для друку","Excel — для редагування")') >= 3
    assert '"xlsx" if selected_report_kind.get().startswith("Excel") else "pdf"' in source
    assert '"xlsx" if self.work_report_format.get().startswith("Excel") else "pdf"' in source
    assert 'ttk.Button(report_bar,text="Excel"' not in source
    assert 'ttk.Button(report_bar,text="PDF"' not in source


def test_control_340_save_wording_matches_visible_report_name():
    release_source = read("src/taxo/v9_release.py")
    extension_source = read("src/taxo/work_analysis_ext.py")
    assert "Зберегти аналіз у PDF" not in release_source
    assert "PDF аналізу №340" not in release_source
    assert "PDF аналізу №340" not in extension_source
    assert "Зберегти Контроль №340 у PDF" in release_source
    assert "PDF Контролю №340" in release_source
    assert "PDF Контролю №340" in extension_source
    catalog = read("src/taxo/localization_catalogs.py")
    assert '("Зберегти Контроль №340 у PDF",' in catalog


def test_feature_loss_gate_documents_intentional_button_consolidation():
    source = read("tests/test_full_taxo_ui_surface_gate.py")
    for old in (
        '"Табель П-5 — PDF"',
        '"Табель П-5 — Excel"',
        '"Відкрити останній PDF"',
        '"Відкрити останній Excel"',
    ):
        assert old in source
    assert '("src/taxo/vehicle_documents_report_ui.py", "Button", "PDF")' in source
    assert '("src/taxo/vehicle_documents_report_ui.py", "Button", "Excel")' in source
    assert '("main.py", "Button", "PDF")' in source
    assert '("main.py", "Button", "Excel")' in source


def test_release_notes_capture_r5_scope():
    notes = read("docs/releases/RELEASE_NOTES_v10.28-r6.md")
    assert "Taxo 10.28-r6" in notes
    assert "П-5" in notes
    assert "Стан документів транспортних засобів" in notes
    assert "Контроль №340" in notes
    assert "DB/schema" in notes
    assert "Stable/Latest" in notes
