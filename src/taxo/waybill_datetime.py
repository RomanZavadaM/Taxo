# -*- coding: utf-8 -*-
"""Waybill date/time display helpers.

Extracted from main.py in Taxo 10.27-r1 as a behavior-preserving
architecture step. The module has no Tk dependency and no dependency on
main.py.
"""
from __future__ import annotations

from datetime import datetime, timedelta


def waybill_date_range_label(start_date, end_date=None):
    """Дата або повний інтервал дат однієї багатодобової шляхівки."""
    if isinstance(start_date, str):
        start_date=datetime.strptime(start_date, "%Y-%m-%d").date()
    if isinstance(end_date, str):
        end_date=datetime.strptime(end_date, "%Y-%m-%d").date()
    end_date=end_date or start_date
    if end_date <= start_date:
        return start_date.strftime("%d.%m.%Y")
    return f"{start_date.strftime('%d.%m.%Y')} - {end_date.strftime('%d.%m.%Y')}"


def waybill_time_label(work_date, day_offset, time_value, show_date=False, separator=" "):
    """Фактична календарна дата й час для друку замість службового D+N."""
    if not time_value:
        return ""
    if isinstance(work_date, str):
        work_date=datetime.strptime(work_date, "%Y-%m-%d").date()
    day_offset=int(day_offset or 0)
    actual_date=work_date+timedelta(days=day_offset)
    if show_date or day_offset:
        return f"{actual_date.strftime('%d.%m.%Y')}{separator}{time_value}"
    return time_value
