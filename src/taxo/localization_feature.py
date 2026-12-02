# -*- coding: utf-8 -*-
"""Visible UI-language selector for Taxo 10.27-r3."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from localization import (
    LANGUAGE_NAMES,
    SUPPORTED_LOCALES,
    current_locale,
    language_choices,
    locale_from_language_name,
    normalize_locale,
    tr,
)


def install(core, base_app):
    class LocalizedTaxoApp(base_app):
        def build_menu(self):
            result = super().build_menu()
            menubar = getattr(self, "_app_menu", None)
            if menubar is None:
                return result

            language_menu = tk.Menu(menubar, tearoff=0)
            self._ui_language_menu_var = tk.StringVar(
                value=LANGUAGE_NAMES[normalize_locale(current_locale())]
            )
            for name in language_choices():
                language_menu.add_radiobutton(
                    label=name,
                    value=name,
                    variable=self._ui_language_menu_var,
                    command=lambda n=name: self._select_ui_language_name(n),
                )
            menubar.add_cascade(label="Мова / Language", menu=language_menu)
            return result

        def _select_ui_language_name(self, name):
            self._select_ui_language(locale_from_language_name(name))

        def _select_ui_language(self, code):
            code = normalize_locale(code)
            previous = normalize_locale(core.get_setting("ui_language", "uk"))
            core.set_setting("ui_language", code)
            self._ui_language_menu_var.set(LANGUAGE_NAMES[code])
            if code == previous:
                return
            messagebox.showinfo(
                tr("Мову збережено", code),
                tr(
                    "Мову інтерфейсу збережено. Зміна застосовується після перезапуску Taxo. "
                    "Робочі дані та канонічні значення у базі не змінюються.",
                    code,
                ),
                parent=self,
            )

    LocalizedTaxoApp.__name__ = "LocalizedTaxoApp"
    return LocalizedTaxoApp
