# -*- coding: utf-8 -*-
"""Pure calendar/date presentation helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
import calendar
from datetime import date, datetime


MONTH_NAMES_UA = (
    "Січень", "Лютий", "Березень", "Квітень", "Травень", "Червень",
    "Липень", "Серпень", "Вересень", "Жовтень", "Листопад", "Грудень",
)


def fmt_date(value):
    if not value:
        return ""
    try:
        return datetime.strptime(value, "%Y-%m-%d").strftime("%d.%m.%Y")
    except ValueError:
        return value


def month_dates(year, month):
    days = calendar.monthrange(year, month)[1]
    return [date(year, month, day) for day in range(1, days + 1)]


def month_name_ua(month):
    try:
        return MONTH_NAMES_UA[int(month) - 1]
    except Exception:
        return str(month)
