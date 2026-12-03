# -*- coding: utf-8 -*-
"""Stable filename contract for the P-5 personnel timesheet report.

This module is intentionally UI-free. It keeps report naming out of the large
personnel UI module and makes the two employee scopes impossible to confuse.
"""
from __future__ import annotations


def p5_report_filename(year, month, active_only=True, extension="pdf"):
    """Return type + YYYY-MM + employee scope + extension."""
    year = int(year)
    month = int(month)
    if month < 1 or month > 12:
        raise ValueError("month must be in 1..12")
    ext = str(extension or "").strip().lower().lstrip(".")
    if ext not in ("pdf", "xlsx"):
        raise ValueError("P-5 extension must be pdf or xlsx")
    scope = "активні-працівники" if bool(active_only) else "усі-працівники"
    return f"Табель_П5_{year:04d}-{month:02d}_{scope}.{ext}"
