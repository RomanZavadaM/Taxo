# -*- coding: utf-8 -*-
"""Pure route-schedule parsing helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
import re


ROUTE_POINT_TYPES = ("АТП", "Зупинка", "Автостанція", "Відпочинок", "Нічліг", "Інше")


def time_to_minutes(value):
    try:
        h, m = map(int, value.strip().split(":"))
        if not (0 <= h <= 23 and 0 <= m <= 59):
            raise ValueError
        return h * 60 + m
    except Exception:
        raise ValueError(f"Невірний час: {value}")


def parse_hhmm(value):
    """Перевірити HH:MM і повернути кількість хвилин від початку доби."""
    return time_to_minutes(value)


def parse_route_schedule_text(raw, start_day=0, previous_absolute=None):
    """Вставлені рядки маршруту з автоматичним обчисленням D+.

    Формат рядка: назва; прибуття; відправлення; тип; примітка.
    Роздільником може бути Tab, крапка з комою або вертикальна риска.
    Явний день необов'язковий: D+1 00:40. Без нього перехід через
    північ визначається за зменшенням часу.
    """
    rows = []
    current_day = max(0, int(start_day or 0))
    previous_abs = previous_absolute

    def parse_moment(token):
        nonlocal current_day, previous_abs
        token = (token or "").strip()
        if token in {"", "-", "—"}:
            return current_day, ""
        match = re.fullmatch(r"(?:D\+\s*(\d+)\s+)?(\d{1,2}:\d{2})", token, re.IGNORECASE)
        if not match:
            raise ValueError(f"Невірний час «{token}». Використовуйте ГГ:ХХ або D+1 ГГ:ХХ.")
        explicit = match.group(1)
        value = match.group(2)
        minutes = time_to_minutes(value)
        day = int(explicit) if explicit is not None else current_day
        absolute = day * 1440 + minutes
        if explicit is None and previous_abs is not None and absolute < previous_abs:
            day = previous_abs // 1440 + 1
            absolute = day * 1440 + minutes
        if not 0 <= day <= 7:
            raise ValueError("Автоматичний день вийшов за межі D+0…D+7.")
        current_day = day
        previous_abs = absolute
        return day, value

    for line_no, line in enumerate((raw or "").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        separator = "\t" if "\t" in line else ";" if ";" in line else "|" if "|" in line else None
        parts = [part.strip() for part in (line.split(separator) if separator else [line])]
        name = parts[0] if parts else ""
        if name.casefold() in {"назва", "зупинка", "назва точки", "точка маршруту"}:
            continue
        if not name:
            raise ValueError(f"Рядок {line_no}: немає назви точки.")
        single_time = len(parts) == 2
        arrival_token = parts[1] if len(parts) > 1 else ""
        departure_token = parts[1] if single_time else parts[2] if len(parts) > 2 else ""
        point_type = parts[3] if len(parts) > 3 else "Зупинка"
        note = parts[4] if len(parts) > 4 else ""
        if point_type not in ROUTE_POINT_TYPES:
            note = "; ".join(x for x in (point_type, note) if x)
            point_type = "Зупинка"
        arrival_day, arrival_time = parse_moment(arrival_token)
        departure_day, departure_time = parse_moment(departure_token)
        rows.append({
            "stop_name": name,
            "arrival_time": arrival_time,
            "departure_time": departure_time,
            "note": note,
            "day_offset": arrival_day if arrival_time else departure_day,
            "arrival_day_offset": arrival_day,
            "departure_day_offset": departure_day,
            "point_type": point_type,
            "_single_time": single_time,
        })
        if len(rows) > 15:
            raise ValueError("У напрямку може бути не більше 15 точок форми № 1-АП.")
    if not rows:
        raise ValueError("Вставте хоча б одну точку маршруту.")

    # У найпростішому двоколонковому варіанті «Точка | Час» перша
    # точка має лише відправлення, остання — лише прибуття, а проміжні
    # використовують один плановий час для обох граф форми.
    for index, row in enumerate(rows):
        if row.pop("_single_time", False):
            if index == 0:
                row["arrival_time"] = ""
            if index == len(rows) - 1:
                row["departure_time"] = ""
            row["day_offset"] = (
                row["arrival_day_offset"] if row["arrival_time"] else row["departure_day_offset"]
            )
    return rows


def route_schedule_to_text(rows):
    def moment(day, value):
        return f"D+{int(day or 0)} {value}" if value else ""

    return "\n".join(
        "\t".join((
            str(row.get("stop_name", "")),
            moment(row.get("arrival_day_offset", 0), row.get("arrival_time", "")),
            moment(row.get("departure_day_offset", 0), row.get("departure_time", "")),
            str(row.get("point_type", "Зупинка")),
            str(row.get("note", "")),
        ))
        for row in rows
    )
