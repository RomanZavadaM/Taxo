# -*- coding: utf-8 -*-
"""Pure monthly-shift presentation helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
import hashlib


def monthly_shift_report_filename(year, month, kind, driver_ids=None, extension="pdf", driver_names=None):
    """Зрозуміла назва за типом, періодом та іменами вибраних людей."""
    kinds={"graph":"Графік_змінності","detail":"Деталізація_змін"}
    if kind not in kinds or extension not in ("pdf","xlsx"):
        raise ValueError("Невідомий тип звіту")
    selected=None if driver_ids is None else sorted({int(value) for value in driver_ids})
    names=driver_names or {}
    def short_name(identifier, first_two=False):
        value=str(names.get(identifier, "") or "").strip()
        words=["".join(ch for ch in word if ch.isalnum() or ch=="-")
               for word in value.split()]
        words=[word for word in words if word]
        if words:
            return "-".join(words[:2] if first_two else words[:1])
        return f"ID-{identifier}"
    if selected is None:
        audience="усі-водії"
    elif len(selected)==1:
        audience=short_name(selected[0],first_two=True)
    else:
        digest=hashlib.sha256(",".join(map(str,selected)).encode("ascii")).hexdigest()[:6]
        first="-".join(short_name(identifier) for identifier in selected[:2])
        audience=f"{first}-та-ще-{len(selected)-2}-{digest}" if len(selected)>2 else f"{first}-{digest}"
    return f"{kinds[kind]}_{int(year)}-{int(month):02d}_{audience}.{extension}"


def _monthly_shift_print_cell(cell):
    """Читабельний друк клітинки.

    Час навмисно ставимо у два окремі рядки:
        06:30
        20:00
        3 част.
    Так цифри не стискаються і не переносяться посеред часу.
    """
    if not cell:
        return ""
    parts=str(cell).splitlines()
    if len(parts)>=2 and ":" in parts[0] and ":" in parts[1]:
        out=[parts[0],parts[1]]
        if len(parts)>=3 and parts[2]:
            out.append(parts[2])
        return "\n".join(out)
    return str(cell)


def _split_month_days_a4(days):
    """Ділить місяць на 3 читабельні частини для A4 landscape.

    31 день -> 11 + 10 + 10
    30 днів -> 10 + 10 + 10
    29 днів -> 10 + 10 + 9
    28 днів -> 10 + 9 + 9
    """
    days=list(days)
    if not days:
        return []
    q, r = divmod(len(days), 3)
    sizes=[q + (1 if i < r else 0) for i in range(3)]
    out=[]
    pos=0
    for size in sizes:
        if size:
            out.append(days[pos:pos+size])
            pos += size
    return out
