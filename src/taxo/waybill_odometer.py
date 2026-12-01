# -*- coding: utf-8 -*-
"""Waybill odometer parsing, diagnostics and persistence.

Extracted from main.py in Taxo 10.26-r10 as a behavior-preserving
architecture step. The module has no Tk dependency and receives the
database connection explicitly from the caller.
"""
from __future__ import annotations

from datetime import datetime


def parse_optional_odometer(value):
    """Allow an empty value; an entered odometer value must be whole km."""
    raw = str(value or "").strip().replace(" ", "")
    if not raw:
        return None
    if not raw.isdigit():
        raise ValueError(
            "Показник спідометра має бути цілим невід'ємним числом кілометрів."
        )
    return int(raw)


def parse_optional_route_distance(value):
    """Optional planned route distance, stored as positive whole km."""
    raw = str(value or "").strip().replace(" ", "")
    if not raw:
        return None
    if not raw.isdigit() or int(raw) <= 0:
        raise ValueError(
            "Плановий пробіг має бути цілим додатним числом кілометрів або порожнім."
        )
    return int(raw)


def planned_odometer_end(start_value, planned_distance_km):
    """Calculate a forecast without turning it into an actual reading."""
    if start_value is None or planned_distance_km is None:
        return None
    return int(start_value) + int(planned_distance_km)


def odometer_display(start_value, end_value):
    if start_value is None and end_value is None:
        return "—"
    left = "—" if start_value is None else f"{int(start_value):,}".replace(",", " ")
    right = "—" if end_value is None else f"{int(end_value):,}".replace(",", " ")
    suffix = ""
    if start_value is not None and end_value is not None:
        suffix = f" ({int(end_value) - int(start_value):+d} км)"
    return f"{left} → {right}{suffix}"


def waybill_mileage_display(start_value, end_value, planned_distance_km=None):
    actual = odometer_display(start_value, end_value)
    plan = (
        f"план {int(planned_distance_km)} км"
        if planned_distance_km is not None
        else ""
    )
    if actual == "—":
        return plan or "—"
    return f"{actual}; {plan}" if plan else actual


def odometer_consistency_warnings(
    con,
    vehicle_id,
    start_value=None,
    end_value=None,
    reading_at="",
    exclude_source_id=None,
    planned_distance_km=None,
):
    """Diagnostics only: warnings never block saving."""
    warnings = []
    if start_value is not None and end_value is not None and end_value < start_value:
        warnings.append("Кінцевий показник менший за початковий.")
    if (
        start_value is not None
        and end_value is not None
        and planned_distance_km is not None
        and int(planned_distance_km) > 0
        and int(end_value) >= int(start_value)
    ):
        actual_distance = int(end_value) - int(start_value)
        planned_distance = int(planned_distance_km)
        deviation = actual_distance - planned_distance
        tolerance = max(10, planned_distance * 0.10)
        if abs(deviation) > tolerance:
            warnings.append(
                f"Фактичний пробіг {actual_distance} км відрізняється від планового "
                f"{planned_distance} км на {deviation:+d} км."
            )
    if not vehicle_id:
        return warnings
    probe = start_value if start_value is not None else end_value
    if probe is None:
        return warnings
    params = [vehicle_id]
    sql = """SELECT reading_km,reading_at,source_type FROM vehicle_odometer_readings
             WHERE vehicle_id=?"""
    if reading_at:
        sql += " AND (COALESCE(reading_at,'')='' OR reading_at<=?)"
        params.append(reading_at)
    if exclude_source_id is not None:
        sql += " AND NOT (source_type='waybill' AND source_id=?)"
        params.append(exclude_source_id)
    sql += " ORDER BY COALESCE(reading_at,'' ) DESC,id DESC LIMIT 1"
    previous = con.execute(sql, params).fetchone()
    if previous and int(probe) < int(previous["reading_km"]):
        label = (previous["reading_at"] or "раніше").replace("T", " ")
        warnings.append(
            f"Новий показник {int(probe)} км менший за попередній "
            f"{int(previous['reading_km'])} км ({label}, джерело: {previous['source_type']})."
        )
    return warnings


def save_waybill_odometer_readings(
    con,
    worklog_id,
    vehicle_id,
    driver_id,
    work_date,
    start_value=None,
    end_value=None,
    start_at="",
    end_at="",
    notes="",
):
    """Save or clear optional readings attached to one worklog/waybill."""
    now = datetime.now().isoformat(timespec="seconds")
    for kind, value, stamp in (
        ("start", start_value, start_at),
        ("end", end_value, end_at),
    ):
        if value is None:
            con.execute(
                "DELETE FROM vehicle_odometer_readings "
                "WHERE source_type='waybill' AND source_id=? AND reading_kind=?",
                (worklog_id, kind),
            )
            continue
        con.execute(
            """INSERT INTO vehicle_odometer_readings(
                   vehicle_id,driver_id,work_date,reading_at,reading_kind,reading_km,
                   source_type,source_id,notes,created_at,updated_at
               ) VALUES(?,?,?,?,?,?,'waybill',?,?,?,?)
               ON CONFLICT(source_type,source_id,reading_kind) DO UPDATE SET
                   vehicle_id=excluded.vehicle_id,driver_id=excluded.driver_id,
                   work_date=excluded.work_date,reading_at=excluded.reading_at,
                   reading_km=excluded.reading_km,notes=excluded.notes,
                   updated_at=excluded.updated_at""",
            (
                vehicle_id,
                driver_id,
                work_date,
                stamp,
                kind,
                int(value),
                worklog_id,
                notes,
                now,
                now,
            ),
        )
    distance = (
        int(end_value) - int(start_value)
        if start_value is not None and end_value is not None
        else None
    )
    con.execute(
        """UPDATE waybills SET odometer_start=?,odometer_end=?,distance_km=?,updated_at=?
             WHERE worklog_id=?""",
        (start_value, end_value, distance, now, worklog_id),
    )


def get_waybill_odometer_readings(con, worklog_id):
    rows = con.execute(
        """SELECT reading_kind,reading_km FROM vehicle_odometer_readings
             WHERE source_type='waybill' AND source_id=?""",
        (worklog_id,),
    ).fetchall()
    values = {row["reading_kind"]: int(row["reading_km"]) for row in rows}
    return values.get("start"), values.get("end")
