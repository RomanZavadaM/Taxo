# -*- coding: utf-8 -*-
"""Static localization coverage for visible Tk/ttk UI literals.

This deliberately scans presentation boundaries only. Persisted business
values, official Ukrainian output forms, SQL, reports and document bodies are
outside this gate.
"""
from __future__ import annotations

import ast
import re
import unittest
from pathlib import Path

import localization
import localization_catalogs

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [ROOT / "main.py", ROOT / "taxo_app.py"] + sorted((ROOT / "src" / "taxo").glob("*.py"))

TEXT_KEYWORD_CALLS = {
    "Label", "Button", "Checkbutton", "Radiobutton", "LabelFrame", "Menubutton",
    "configure", "config", "heading", "add",
}
LABEL_KEYWORD_CALLS = {"add_command", "add_cascade", "add_checkbutton", "add_radiobutton"}
TITLE_KEYWORD_CALLS = {
    "askopenfilename", "askopenfilenames", "asksaveasfilename", "askdirectory",
}
DIALOG_CALLS = {
    "showinfo", "showwarning", "showerror", "askquestion", "askokcancel",
    "askyesno", "askyesnocancel", "askretrycancel",
}
SIMPLE_DIALOG_CALLS = {"askstring", "askinteger", "askfloat"}


def _call_name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


def _literal_text(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Call) and _call_name(node.func) in {"tr", "_tr"}:
        return "{localized}"
    if isinstance(node, ast.JoinedStr):
        parts = []
        for value in node.values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                parts.append(value.value)
            elif isinstance(value, ast.FormattedValue):
                nested = _literal_text(value.value)
                parts.append("{localized}" if nested == "{localized}" else "{…}")
        return "".join(parts)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _literal_text(node.left)
        right = _literal_text(node.right)
        if left is not None and right is not None:
            return left + right
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        left = _literal_text(node.left)
        if left is not None:
            return re.sub(
                r"%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.\d+|\.\*)?[hlL]?[diouxXeEfFgGcrsa%]",
                lambda match: "%" if match.group(0) == "%%" else "{…}",
                left,
            )
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "format"
    ):
        base = _literal_text(node.func.value)
        if base is not None:
            return re.sub(r"\{[^{}]*\}", "{…}", base)
    return None


def _literal_choice_values(node, constants):
    if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
        values = []
        for item in node.elts:
            text = _literal_text(item)
            if text is None:
                return ()
            values.append(text)
        return tuple(values)
    if isinstance(node, ast.Name):
        return constants.get(node.id, ())
    if isinstance(node, ast.Call) and _call_name(node.func) in {"tuple", "list"} and node.args:
        return _literal_choice_values(node.args[0], constants)
    return ()


def _module_literal_choices(tree):
    constants = {}
    for node in tree.body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        value = node.value
        choices = _literal_choice_values(value, constants)
        if not choices:
            continue
        for target in targets:
            if isinstance(target, ast.Name):
                constants[target.id] = choices
    return constants


def _add(out, path, node, text, kind):
    if not text or not localization.contains_ukrainian(text):
        return
    out.append((path.relative_to(ROOT).as_posix(), getattr(node, "lineno", 0), kind, text))


def _visible_literals(path):
    tree = ast.parse(path.read_text("utf-8"), filename=str(path))
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = _call_name(node.func)

            if name in {"tr", "_tr"} and node.args:
                _add(out, path, node, _literal_text(node.args[0]), "explicit-tr")

            if name in TEXT_KEYWORD_CALLS:
                for kw in node.keywords:
                    if kw.arg == "text":
                        _add(out, path, node, _literal_text(kw.value), "text")

            if name in LABEL_KEYWORD_CALLS:
                for kw in node.keywords:
                    if kw.arg == "label":
                        _add(out, path, node, _literal_text(kw.value), "menu-label")

            if name == "title" and node.args:
                _add(out, path, node, _literal_text(node.args[0]), "window-title")

            if name in TITLE_KEYWORD_CALLS:
                for kw in node.keywords:
                    if kw.arg == "title":
                        _add(out, path, node, _literal_text(kw.value), "dialog-title")
                    elif kw.arg == "filetypes" and isinstance(kw.value, (ast.Tuple, ast.List)):
                        for item in kw.value.elts:
                            if isinstance(item, (ast.Tuple, ast.List)) and item.elts:
                                _add(out, path, node, _literal_text(item.elts[0]), "filetype")

            if name in DIALOG_CALLS:
                if len(node.args) > 0:
                    _add(out, path, node, _literal_text(node.args[0]), "dialog-title")
                if len(node.args) > 1:
                    _add(out, path, node, _literal_text(node.args[1]), "dialog-message")

            if name in SIMPLE_DIALOG_CALLS:
                if len(node.args) > 0:
                    _add(out, path, node, _literal_text(node.args[0]), "dialog-title")
                if len(node.args) > 1:
                    _add(out, path, node, _literal_text(node.args[1]), "dialog-prompt")

        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            value = node.value
            for target in targets:
                if (
                    isinstance(target, ast.Subscript)
                    and isinstance(target.slice, ast.Constant)
                    and target.slice.value == "text"
                ):
                    _add(out, path, node, _literal_text(value), "text-assignment")
    return out


class LocalizationSurfaceR3Tests(unittest.TestCase):
    def test_literal_combobox_choices_have_display_translation(self):
        failures = []
        for path in SOURCES:
            if path.name == "localization_catalogs.py":
                continue
            tree = ast.parse(path.read_text("utf-8"), filename=str(path))
            constants = _module_literal_choices(tree)
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call) or _call_name(node.func) != "Combobox":
                    continue
                values_node = next((kw.value for kw in node.keywords if kw.arg == "values"), None)
                if values_node is None:
                    continue
                for source in _literal_choice_values(values_node, constants):
                    if not localization.contains_ukrainian(source):
                        continue
                    for locale in localization_catalogs.SUPPORTED_LOCALES[1:]:
                        rendered = localization.tr(source, locale)
                        if localization.contains_ukrainian(rendered):
                            failures.append(
                                f"{path.relative_to(ROOT).as_posix()}:{getattr(node, 'lineno', 0)} "
                                f"{locale} {source!r} -> {rendered!r}"
                            )
        if failures:
            self.fail(
                "Literal Combobox choices lack display localization "
                f"({len(failures)} cases):\n" + "\n".join(failures[:300])
            )

    def test_visible_ui_literals_have_no_ukrainian_residue_in_non_uk_locales(self):
        visible = []
        for path in SOURCES:
            if path.name in {"localization_catalogs.py"}:
                continue
            visible.extend(_visible_literals(path))

        self.assertGreater(len(visible), 100, "UI surface audit unexpectedly found too little text")

        failures = {}
        for locale in localization_catalogs.SUPPORTED_LOCALES[1:]:
            for filename, line, kind, source in visible:
                # A catalog entry containing the audit placeholder "{…}" would
                # not match the real runtime value. Probe formatted strings
                # with a neutral dynamic value so phrase-level translation is
                # required around user/runtime data.
                probe = source.replace("{…}", "TAXO_DYNAMIC_123")
                rendered = localization.tr(probe, locale)
                if localization.contains_ukrainian(rendered):
                    key = (filename, line, kind, source)
                    failures.setdefault(key, []).append(locale)

        if failures:
            rows = []
            for (filename, line, kind, source), locales in failures.items():
                rows.append(
                    f"{filename}:{line} [{kind}] locales={','.join(locales)} source={source!r}"
                )
            self.fail(
                "Visible UI localization residue remains "
                f"({len(failures)} unique UI literals; "
                f"{sum(len(v) for v in failures.values())} locale/string cases):\n"
                + "\n".join(rows[:500])
            )


if __name__ == "__main__":
    unittest.main()
