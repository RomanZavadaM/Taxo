# -*- coding: utf-8 -*-
"""Pure schedule-audit presentation helpers extracted from main.py.

No Tk, database, workspace, or main dependency belongs here.
Historical main.<name> access is preserved through import/re-export.
"""


def schedule_audit_day_status_text(data):
    """Human-readable one-line status for the currently visible schedule day."""
    data = data or {}
    findings = list(data.get("findings") or [])
    inspected = int(data.get("inspected_day_records") or 0)
    if findings:
        return f"⚠ день: {len(findings)} помилк."
    if inspected <= 0:
        return "○ день: записів для аудиту немає"
    exact = int(data.get("exact_day_records") or 0)
    if exact <= 0:
        return "○ день: є запис, але точний час не задано"
    return "✓ день: помилок введення немає"
