# -*- coding: utf-8 -*-
"""Pure clock-duration helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
from datetime import datetime, timedelta

from route_schedule import time_to_minutes


def parse_hours(start, end):
    try:
        a = datetime.strptime(start, "%H:%M")
        b = datetime.strptime(end, "%H:%M")
        if b < a:
            b += timedelta(days=1)
        return round((b - a).seconds / 3600, 2)
    except Exception:
        return 0.0


def duration_minutes(start, end):
    a = time_to_minutes(start)
    b = time_to_minutes(end)
    if b <= a:
        b += 24 * 60
    return b - a


def segment_duration(start, end):
    return round(duration_minutes(start, end) / 60.0, 2)


def _interval_overlap_minutes(start_dt, end_dt, target_date):
    day_start = datetime.combine(target_date, datetime.min.time())
    day_end = day_start + timedelta(days=1)
    return max(
        0,
        int((min(end_dt, day_end) - max(start_dt, day_start)).total_seconds() // 60),
    )
