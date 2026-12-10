# -*- coding: utf-8 -*-
"""Pure personnel identity/employment helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
from datetime import date, datetime


def driver_employment_start(driver):
    """Повертає дату прийняття; порожня/стара некоректна дата не ламає історію."""
    if not driver:
        return None
    try:
        value = (driver["employment_date"] or "").strip()
    except (KeyError, TypeError, AttributeError):
        return None
    if not value:
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def employee_employed_on(employee, target_date):
    """Whether an employee belongs to the personnel timesheet on a date."""
    if isinstance(target_date, str):
        target_date = date.fromisoformat(target_date)
    try:
        started = date.fromisoformat((employee["employment_date"] or "").strip())
    except (ValueError, TypeError, KeyError, IndexError):
        started = None
    try:
        finished = date.fromisoformat((employee["dismissal_date"] or "").strip())
    except (ValueError, TypeError, KeyError, IndexError):
        finished = None
    return (started is None or target_date >= started) and (
        finished is None or target_date <= finished
    )


def employee_name(employee):
    return " ".join(
        x
        for x in (
            employee["last_name"],
            employee["first_name"],
            employee["middle_name"],
        )
        if x
    ).strip()
