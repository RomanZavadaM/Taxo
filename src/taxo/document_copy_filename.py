# -*- coding: utf-8 -*-
"""Human-readable suggested names for editable document copies."""
from __future__ import annotations

from pathlib import Path


def editable_docx_copy_filename(original) -> str:
    """Return a Ukrainian suggested filename without changing the source document."""
    if isinstance(original, Path):
        stem = original.stem.strip(" .")
        if stem:
            return f"{stem}_копія-для-редагування.docx"
    return "Підготовлений_документ_копія-для-редагування.docx"
