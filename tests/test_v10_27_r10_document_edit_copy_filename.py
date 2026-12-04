# -*- coding: utf-8 -*-
"""10.27-r10 pre-version — editable DOCX copy filenames are user-facing Ukrainian."""
from pathlib import Path

from document_copy_filename import editable_docx_copy_filename


ROOT = Path(__file__).resolve().parents[1]


def test_editable_copy_keeps_original_stem_and_uses_ukrainian_action():
    assert (
        editable_docx_copy_filename(Path("Output/Наказ №30.docx"))
        == "Наказ №30_копія-для-редагування.docx"
    )


def test_editable_copy_fallback_is_human_readable_and_not_technical():
    name = editable_docx_copy_filename(None)
    assert name == "Підготовлений_документ_копія-для-редагування.docx"
    assert "_edit" not in name
    assert "Taxo_document" not in name


def test_document_catalog_uses_shared_filename_helper():
    source = (ROOT / "src/taxo/document_catalog_ui.py").read_text("utf-8")
    assert "from document_copy_filename import editable_docx_copy_filename" in source
    assert "initial = editable_docx_copy_filename(original)" in source
    assert 'original.stem + "_edit.docx"' not in source
    assert '"Taxo_document_edit.docx"' not in source


def test_start_package_requires_filename_helper():
    start = (ROOT / "START.bat").read_text("utf-8")
    assert "document_copy_filename.py" in start
