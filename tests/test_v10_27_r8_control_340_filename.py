# -*- coding: utf-8 -*-
from pathlib import Path

from taxo import work_analysis_ext as ext


def test_control_340_filename_matches_user_facing_report_name():
    path = ext.analysis_pdf_default_path(
        Path("Output"),
        "Завада/Роман",
        {"year": 2026, "month": 9},
    )
    assert path.name == "Контроль_340_2026-09_Завада_Роман.pdf"


def test_control_340_filename_uses_readable_period_before_driver():
    path = ext.analysis_pdf_default_path(
        Path("Output"),
        "Іван Петренко",
        {"year": 2026, "month": 12},
    )
    assert path.name == "Контроль_340_2026-12_Іван_Петренко.pdf"
    assert "Аналіз_340" not in path.name


def test_control_340_ui_uses_shared_filename_helper():
    source = Path("src/taxo/v9_release.py").read_text(encoding="utf-8")
    assert "analysis_pdf_default_path(core.OUTPUT_DIR, driver_name, data)" in source
    assert 'initialfile=default' in source
