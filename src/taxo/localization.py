# -*- coding: utf-8 -*-
"""Display-only runtime localization for Taxo.

Ukrainian remains the canonical language for business values and persisted
records.  This module translates widget chrome and dialog text at the Tk/ttk
boundary.  It also gives readonly Combobox choices a display<->canonical map so
translated choices never leak into SQLite/settings.

The patch is deliberately installed once, before App construction.
"""
from __future__ import annotations

import re
import weakref
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog

from localization_catalogs import CATALOGS, LANGUAGE_NAMES, SUPPORTED_LOCALES


DEFAULT_LOCALE = "uk"
_LOCALE = DEFAULT_LOCALE
_INSTALLED = False
_VAR_CHOICE_MAPS = {}
_COMBO_CHOICE_MAPS = weakref.WeakKeyDictionary()
_UK_RE = re.compile(r"[А-Яа-яІіЇїЄєҐґ]")


def normalize_locale(value):
    value = str(value or "").strip()
    aliases = {
        "ua": "uk",
        "uk-UA": "uk",
        "en-US": "en",
        "en-GB": "en",
        "de-DE": "de",
        "es-ES": "es",
        "fr-FR": "fr",
        "ko-KR": "ko",
        "ja-JP": "ja",
        "zh": "zh-CN",
        "zh_CN": "zh-CN",
        "zh-Hans": "zh-CN",
    }
    value = aliases.get(value, value)
    return value if value in SUPPORTED_LOCALES else DEFAULT_LOCALE


def set_locale(value):
    global _LOCALE
    _LOCALE = normalize_locale(value)
    return _LOCALE


def current_locale():
    return _LOCALE


def language_name(locale=None):
    return LANGUAGE_NAMES[normalize_locale(locale or _LOCALE)]


def language_choices():
    return tuple(LANGUAGE_NAMES[code] for code in SUPPORTED_LOCALES)


def locale_from_language_name(value):
    value = str(value or "").strip()
    for code, name in LANGUAGE_NAMES.items():
        if value == name:
            return code
    return normalize_locale(value)


def contains_ukrainian(value):
    return bool(_UK_RE.search(str(value or "")))


def _looks_like_path_or_url(value):
    value = str(value or "")
    return (
        "://" in value
        or re.search(r"^[A-Za-z]:[\\/]", value) is not None
        or value.startswith("\\\\")
    )


def tr(value, locale=None):
    """Translate display text without mutating source/business values."""
    if value is None or not isinstance(value, str):
        return value
    loc = normalize_locale(locale or _LOCALE)
    if loc == "uk" or not value:
        return value

    catalog = CATALOGS[loc]
    exact = catalog.get(value)
    if exact is not None:
        return exact

    # File paths and URLs are user/environment data; never rewrite them.
    if _looks_like_path_or_url(value):
        return value

    translated = value
    # Longest-first phrase replacement makes formatted strings such as
    # "Робоче місце: DESKTOP-01" localizable while preserving dynamic data.
    for source in sorted(catalog, key=len, reverse=True):
        safe_short = {"МБ", "км", "дн.", "П-5", "ЄДРПОУ"}
        if (len(source) < 4 and source not in safe_short) or source not in translated:
            continue
        target = catalog[source]
        # Add a word boundary only when that edge of the phrase is itself a
        # word character. A phrase ending in punctuation/whitespace must still
        # match before runtime values such as numbers, names and IDs.
        left = r"(?<!\w)" if re.match(r"\w", source[0], re.UNICODE) else ""
        right = r"(?!\w)" if re.match(r"\w", source[-1], re.UNICODE) else ""
        pattern = left + re.escape(source) + right
        translated = re.sub(pattern, lambda _m, t=target: t, translated)
    return translated


def _translate_kwargs(kwargs):
    if not kwargs:
        return kwargs
    if "text" not in kwargs or not isinstance(kwargs.get("text"), str):
        return kwargs
    out = dict(kwargs)
    out["text"] = tr(out["text"])
    return out


def _patch_widget_init(cls):
    original = getattr(cls, "__init__")
    if getattr(original, "_taxo_i18n", False):
        return

    def localized_init(self, *args, **kwargs):
        return original(self, *args, **_translate_kwargs(kwargs))

    localized_init._taxo_i18n = True
    localized_init._taxo_original = original
    cls.__init__ = localized_init


def _patch_widget_configure(cls):
    original = getattr(cls, "configure", None)
    if original is None or getattr(original, "_taxo_i18n", False):
        return

    def localized_configure(self, cnf=None, **kwargs):
        if isinstance(cnf, dict):
            cnf = _translate_kwargs(cnf)
        kwargs = _translate_kwargs(kwargs)
        return original(self, cnf, **kwargs)

    localized_configure._taxo_i18n = True
    localized_configure._taxo_original = original
    cls.configure = localized_configure
    # Tkinter keeps config as an alias, so explicitly update it as well.
    cls.config = localized_configure


def _patch_widget_setitem(cls):
    original = getattr(cls, "__setitem__", None)
    if original is None or getattr(original, "_taxo_i18n", False):
        return

    def localized_setitem(self, key, value):
        if key == "text" and isinstance(value, str):
            value = tr(value)
        return original(self, key, value)

    localized_setitem._taxo_i18n = True
    localized_setitem._taxo_original = original
    cls.__setitem__ = localized_setitem


def _choice_mapping(values):
    canonical = tuple(values or ())
    # Combobox values may be either canonical business choices or arbitrary
    # user/entity data (employee names, vehicle labels, document titles).
    # Translate only exact catalog keys. Phrase replacement is intentionally
    # disabled here so user data can never be visually rewritten by accident.
    catalog = CATALOGS[normalize_locale(_LOCALE)]
    displayed = tuple(
        catalog.get(v, v) if isinstance(v, str) else v
        for v in canonical
    )
    if canonical == displayed:
        return None
    c2d = {c: d for c, d in zip(canonical, displayed) if isinstance(c, str)}
    d2c = {d: c for c, d in zip(canonical, displayed) if isinstance(d, str)}
    return {
        "canonical": canonical,
        "displayed": displayed,
        "canonical_to_display": c2d,
        "display_to_canonical": d2c,
    }


def _variable_key(variable, tk_owner=None):
    """Return a stable key without relying on tkinter.Variable hashability."""
    if isinstance(variable, tk.StringVar):
        return (id(variable._tk), str(variable))
    name = str(variable or "").strip()
    if not name or tk_owner is None:
        return None
    return (id(tk_owner), name)


def _register_choice_variable(variable, mapping, tk_owner=None):
    if variable is None or mapping is None:
        return
    key = _variable_key(variable, tk_owner)
    if key is None:
        return
    _VAR_CHOICE_MAPS[key] = mapping
    if isinstance(variable, tk.StringVar):
        try:
            raw = _ORIGINAL_STRINGVAR_GET(variable)
            display = mapping["canonical_to_display"].get(raw, raw)
            if display != raw:
                _ORIGINAL_STRINGVAR_SET(variable, display)
        except tk.TclError:
            pass


def _unregister_choice_variable(variable, tk_owner=None):
    key = _variable_key(variable, tk_owner)
    if key is not None:
        _VAR_CHOICE_MAPS.pop(key, None)


_ORIGINAL_STRINGVAR_GET = tk.StringVar.get
_ORIGINAL_STRINGVAR_SET = tk.StringVar.set
_ORIGINAL_COMBO_INIT = ttk.Combobox.__init__
_ORIGINAL_COMBO_GET = ttk.Combobox.get
_ORIGINAL_COMBO_SET = ttk.Combobox.set
_ORIGINAL_COMBO_CONFIGURE = ttk.Combobox.configure
_ORIGINAL_COMBO_GETITEM = ttk.Combobox.__getitem__
_ORIGINAL_COMBO_SETITEM = ttk.Combobox.__setitem__


def _localized_stringvar_get(self):
    raw = _ORIGINAL_STRINGVAR_GET(self)
    mapping = _VAR_CHOICE_MAPS.get(_variable_key(self))
    if mapping is None:
        return raw
    return mapping["display_to_canonical"].get(raw, raw)


def _localized_stringvar_set(self, value):
    mapping = _VAR_CHOICE_MAPS.get(_variable_key(self))
    if mapping is not None:
        value = mapping["canonical_to_display"].get(value, value)
    return _ORIGINAL_STRINGVAR_SET(self, value)


def _localized_combo_init(self, master=None, **kwargs):
    values = kwargs.get("values")
    variable = kwargs.get("textvariable")
    mapping = _choice_mapping(values) if values is not None else None
    if mapping is not None:
        kwargs = dict(kwargs)
        kwargs["values"] = mapping["displayed"]
    _ORIGINAL_COMBO_INIT(self, master, **kwargs)
    if mapping is not None:
        _COMBO_CHOICE_MAPS[self] = mapping
        _register_choice_variable(variable, mapping, self.tk)


def _localized_combo_get(self):
    raw = _ORIGINAL_COMBO_GET(self)
    mapping = _COMBO_CHOICE_MAPS.get(self)
    if mapping is None:
        return raw
    return mapping["display_to_canonical"].get(raw, raw)


def _localized_combo_set(self, value):
    mapping = _COMBO_CHOICE_MAPS.get(self)
    if mapping is not None:
        value = mapping["canonical_to_display"].get(value, value)
    return _ORIGINAL_COMBO_SET(self, value)


def _localized_combo_configure(self, cnf=None, **kwargs):
    variable = kwargs.get("textvariable")
    values = kwargs.get("values")
    values_changed = values is not None
    mapping = _choice_mapping(values) if values_changed else None
    if mapping is not None:
        kwargs = dict(kwargs)
        kwargs["values"] = mapping["displayed"]
    result = _ORIGINAL_COMBO_CONFIGURE(self, cnf, **kwargs)
    if variable is None:
        try:
            variable = str(_ORIGINAL_COMBO_GETITEM(self, "textvariable") or "")
        except Exception:
            variable = None
    if mapping is not None:
        _COMBO_CHOICE_MAPS[self] = mapping
        _register_choice_variable(variable, mapping, self.tk)
        try:
            raw = _ORIGINAL_COMBO_GET(self)
            display = mapping["canonical_to_display"].get(raw, raw)
            if display != raw:
                _ORIGINAL_COMBO_SET(self, display)
        except tk.TclError:
            pass
    elif values_changed:
        _COMBO_CHOICE_MAPS.pop(self, None)
        _unregister_choice_variable(variable, self.tk)
    return result


def _localized_combo_getitem(self, key):
    if key == "values":
        mapping = _COMBO_CHOICE_MAPS.get(self)
        if mapping is not None:
            return mapping["canonical"]
    return _ORIGINAL_COMBO_GETITEM(self, key)


def _localized_combo_setitem(self, key, value):
    if key == "values":
        mapping = _choice_mapping(value)
        try:
            variable = str(_ORIGINAL_COMBO_GETITEM(self, "textvariable") or "")
        except Exception:
            variable = None
        if mapping is not None:
            _COMBO_CHOICE_MAPS[self] = mapping
            _register_choice_variable(variable, mapping, self.tk)
            result = _ORIGINAL_COMBO_SETITEM(self, key, mapping["displayed"])
            try:
                raw = _ORIGINAL_COMBO_GET(self)
                display = mapping["canonical_to_display"].get(raw, raw)
                if display != raw:
                    _ORIGINAL_COMBO_SET(self, display)
            except tk.TclError:
                pass
            return result
        _COMBO_CHOICE_MAPS.pop(self, None)
        _unregister_choice_variable(variable, self.tk)
    return _ORIGINAL_COMBO_SETITEM(self, key, value)


def _patch_menu():
    for method_name in ("add_command", "add_cascade", "add_checkbutton", "add_radiobutton"):
        original = getattr(tk.Menu, method_name)
        if getattr(original, "_taxo_i18n", False):
            continue

        def make_wrapper(fn):
            def wrapper(self, *args, **kwargs):
                if isinstance(kwargs.get("label"), str):
                    kwargs = dict(kwargs)
                    kwargs["label"] = tr(kwargs["label"])
                return fn(self, *args, **kwargs)
            wrapper._taxo_i18n = True
            return wrapper

        setattr(tk.Menu, method_name, make_wrapper(original))


def _patch_notebook_and_tree():
    original_add = ttk.Notebook.add
    if not getattr(original_add, "_taxo_i18n", False):
        def notebook_add(self, child, **kwargs):
            if isinstance(kwargs.get("text"), str):
                kwargs = dict(kwargs)
                kwargs["text"] = tr(kwargs["text"])
            return original_add(self, child, **kwargs)
        notebook_add._taxo_i18n = True
        ttk.Notebook.add = notebook_add

    original_heading = ttk.Treeview.heading
    if not getattr(original_heading, "_taxo_i18n", False):
        def tree_heading(self, column, option=None, **kwargs):
            if isinstance(kwargs.get("text"), str):
                kwargs = dict(kwargs)
                kwargs["text"] = tr(kwargs["text"])
            return original_heading(self, column, option, **kwargs)
        tree_heading._taxo_i18n = True
        ttk.Treeview.heading = tree_heading


def _patch_titles():
    original = tk.Wm.wm_title
    if getattr(original, "_taxo_i18n", False):
        return

    def localized_title(self, string=None):
        if isinstance(string, str):
            string = tr(string)
        return original(self, string)

    localized_title._taxo_i18n = True
    tk.Wm.wm_title = localized_title
    tk.Wm.title = localized_title


def _patch_messageboxes():
    for name in (
        "showinfo", "showwarning", "showerror",
        "askquestion", "askokcancel", "askyesno", "askyesnocancel",
        "askretrycancel",
    ):
        original = getattr(messagebox, name)
        if getattr(original, "_taxo_i18n", False):
            continue

        def make_wrapper(fn):
            def wrapper(title=None, message=None, **options):
                return fn(tr(title), tr(message), **options)
            wrapper._taxo_i18n = True
            return wrapper

        setattr(messagebox, name, make_wrapper(original))


def _translate_filetypes(filetypes):
    if not filetypes:
        return filetypes
    out = []
    for item in filetypes:
        if isinstance(item, (tuple, list)) and len(item) >= 2:
            row = list(item)
            if isinstance(row[0], str):
                row[0] = tr(row[0])
            out.append(tuple(row))
        else:
            out.append(item)
    return tuple(out)


def _patch_filedialogs():
    for name in (
        "askopenfilename", "askopenfilenames", "asksaveasfilename", "askdirectory"
    ):
        original = getattr(filedialog, name)
        if getattr(original, "_taxo_i18n", False):
            continue

        def make_wrapper(fn):
            def wrapper(**options):
                options = dict(options)
                if isinstance(options.get("title"), str):
                    options["title"] = tr(options["title"])
                if "filetypes" in options:
                    options["filetypes"] = _translate_filetypes(options["filetypes"])
                return fn(**options)
            wrapper._taxo_i18n = True
            return wrapper

        setattr(filedialog, name, make_wrapper(original))


def _patch_simpledialogs():
    for name in ("askstring", "askinteger", "askfloat"):
        original = getattr(simpledialog, name)
        if getattr(original, "_taxo_i18n", False):
            continue

        def make_wrapper(fn):
            def wrapper(title, prompt, **kwargs):
                return fn(tr(title), tr(prompt), **kwargs)
            wrapper._taxo_i18n = True
            return wrapper

        setattr(simpledialog, name, make_wrapper(original))


def install_tk_localization(locale):
    """Install the display boundary once and select the active locale."""
    global _INSTALLED
    set_locale(locale)
    if _INSTALLED:
        return _LOCALE

    for cls in (
        tk.Label, tk.Button, tk.Checkbutton, tk.Radiobutton, tk.LabelFrame,
        tk.Message, tk.Menubutton,
        ttk.Label, ttk.Button, ttk.Checkbutton, ttk.Radiobutton,
        ttk.LabelFrame, ttk.Menubutton,
    ):
        _patch_widget_init(cls)

    # Later configure(text=...) updates are localized too.
    for cls in (tk.Misc, ttk.Widget):
        _patch_widget_configure(cls)
        _patch_widget_setitem(cls)

    _patch_menu()
    _patch_notebook_and_tree()
    _patch_titles()
    _patch_messageboxes()
    _patch_filedialogs()
    _patch_simpledialogs()

    # Preserve canonical Combobox semantics while translating only presentation.
    tk.StringVar.get = _localized_stringvar_get
    tk.StringVar.set = _localized_stringvar_set
    ttk.Combobox.__init__ = _localized_combo_init
    ttk.Combobox.get = _localized_combo_get
    ttk.Combobox.set = _localized_combo_set
    ttk.Combobox.configure = _localized_combo_configure
    ttk.Combobox.config = _localized_combo_configure
    ttk.Combobox.__getitem__ = _localized_combo_getitem
    ttk.Combobox.__setitem__ = _localized_combo_setitem

    _INSTALLED = True
    return _LOCALE
