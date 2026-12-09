# -*- coding: utf-8 -*-
"""Pure report-export value helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
from calendar_values import month_dates


def format_hours(value):
    try:
        return f"{float(value):.2f}".rstrip("0").rstrip(".")
    except Exception:
        return "0"


def _month_export_items(year, month, rows):
    """Return every calendar day, including dates without a worklog row."""
    existing = {row["work_date"]: row for row in rows}
    return [(day, existing.get(day.isoformat())) for day in month_dates(year, month)]


def _default_export_day_type(day):
    # Do not invent work when no row exists.
    return "Вихідний" if day.weekday() >= 5 else ""
