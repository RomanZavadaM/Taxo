# -*- coding: utf-8 -*-
"""Attestation-period parsing and formatting helpers.

Extracted from main.py in Taxo 10.27-r2 as a behavior-preserving
architecture step. The module has no Tk dependency and no dependency on
main.py.
"""
from __future__ import annotations

from datetime import datetime


def parse_attestation_period(value):
    """Розбирає дату/час періоду бланка у відомих форматах."""
    raw=(value or "").strip()
    if not raw:
        return None
    for fmt in (
        "%H:%M %d.%m.%Y",
        "%d.%m.%Y %H:%M",
        "%Y-%m-%d %H:%M",
        "%d.%m.%Y",
        "%Y-%m-%d",
    ):
        try:
            return datetime.strptime(raw,fmt)
        except ValueError:
            pass
    return None


def format_attestation_period(value):
    return value.strftime("%H:%M %d.%m.%Y")
