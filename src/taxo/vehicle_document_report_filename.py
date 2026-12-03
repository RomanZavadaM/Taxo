# -*- coding: utf-8 -*-
"""Human-readable filenames for the vehicle document status report."""

from __future__ import annotations


def vehicle_document_report_filename(report_date, active_only, only_issues, extension):
    ext = str(extension or "").strip().lower().lstrip(".")
    if ext not in ("pdf", "xlsx"):
        raise ValueError("vehicle document report extension must be pdf or xlsx")
    vehicle_scope = "в-експлуатації" if bool(active_only) else "усі-авто"
    status_scope = "проблемні-та-попередження" if bool(only_issues) else "усі-стани"
    return (
        f"Стан_документів_авто_{report_date.isoformat()}_"
        f"{vehicle_scope}_{status_scope}.{ext}"
    )
