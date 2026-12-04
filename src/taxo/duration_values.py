# -*- coding: utf-8 -*-
"""Pure duration-value conversion helpers shared by Taxo runtime modules."""
from decimal import Decimal, ROUND_HALF_UP


def hours_value_to_minutes(value):
    """Convert stored/user duration value to whole minutes.

    Supports decimal hours (2.5 / 2,5) and HH:MM (2:30).
    Legacy decimal values stay interpreted as decimal hours.
    """
    if value is None:
        return 0
    s = str(value).strip().lower()
    if not s:
        return 0
    if ":" in s:
        try:
            h, m = s.split(":", 1)
            h = int(h.strip())
            m = int(m.strip())
            if h < 0 or not (0 <= m <= 59):
                raise ValueError
            return h * 60 + m
        except Exception:
            raise ValueError(f"Невірна тривалість: {value}")
    s = s.replace(",", ".")
    try:
        dec = Decimal(s)
        if dec < 0:
            raise ValueError
        return int((dec * Decimal(60)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    except Exception:
        raise ValueError(f"Невірна тривалість: {value}")


def minutes_to_db_hours(minutes):
    return round(int(minutes) / 60.0, 6)


def minutes_hhmm(minutes):
    m = max(0, int(round(minutes)))
    return f"{m // 60}:{m % 60:02d}"


def minutes_decimal(minutes):
    return round(int(round(minutes)) / 60.0, 2)


def minutes_dual(minutes):
    m = max(0, int(round(minutes)))
    return f"{minutes_hhmm(m)} ({minutes_decimal(m):.2f} год)"


def hours_value_hhmm(value):
    try:
        return minutes_hhmm(hours_value_to_minutes(value))
    except Exception:
        return str(value or "")


def signed_hours_hhmm(value):
    try:
        minutes = int(
            (Decimal(str(value).replace(",", ".")) * Decimal(60)).quantize(
                Decimal("1"), rounding=ROUND_HALF_UP
            )
        )
        sign = "-" if minutes < 0 else "+" if minutes > 0 else ""
        minutes = abs(minutes)
        return f"{sign}{minutes // 60}:{minutes % 60:02d}"
    except Exception:
        return str(value or "")
