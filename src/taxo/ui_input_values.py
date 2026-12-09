# -*- coding: utf-8 -*-
"""Small UI-input value helpers extracted from main.py.

The module intentionally has no Tk, database, workspace, or main imports.
Historical main.<name> access is preserved by import/re-export in main.py.
"""
import sys
from datetime import date, datetime


def _extract_date_from_ui(value):
    s = (value or "").strip()
    # Full datetime field HH:MM DD.MM.YYYY
    if len(s) >= 16 and s[2] == ":":
        tail = s[-10:]
        try:
            return datetime.strptime(tail, "%d.%m.%Y").date()
        except ValueError:
            pass
    for fmt in ("%d.%m.%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return date.today()


def _apply_date_to_ui(variable, chosen):
    old = (variable.get() or "").strip()
    if len(old) >= 16 and old[2] == ":":
        variable.set(f"{old[:5]} {chosen.strftime('%d.%m.%Y')}")
    else:
        variable.set(chosen.strftime("%d.%m.%Y"))


def ctrl_shortcut_action(keysym, keycode=None):
    """Розпізнає Ctrl-команди також при українській розкладці клавіатури."""
    key = (keysym or "").lower()
    aliases = {
        "c": "copy", "с": "copy", "cyrillic_es": "copy",
        "v": "paste", "м": "paste", "cyrillic_em": "paste",
        "x": "cut", "ч": "cut", "cyrillic_che": "cut",
        "a": "select_all", "ф": "select_all", "cyrillic_ef": "select_all",
        "z": "undo", "я": "undo", "cyrillic_ya": "undo",
        "y": "redo", "н": "redo", "cyrillic_en": "redo",
    }
    action = aliases.get(key)
    if action:
        return action
    # На Windows keycode є кодом фізичної клавіші й не залежить від розкладки.
    if sys.platform.startswith("win"):
        return {65: "select_all", 67: "copy", 86: "paste", 88: "cut", 89: "redo", 90: "undo"}.get(keycode)
    return None
