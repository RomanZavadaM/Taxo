# -*- coding: utf-8 -*-
"""Cross-module UI surface regression gate for Taxo.

Detect accidental removal of literal Tk buttons, menu entries, tabs and table
headings compared to the Git base. Covers all current and future modules,
without a manually maintained list of every new action.

This is a tripwire, not a substitute for live widget reachability or
end-to-end workflow tests. Dynamically generated labels require dedicated
function_registry routes and runtime smoke checks.
"""
from collections import Counter
from pathlib import Path
import ast
import subprocess
import unittest


PROJECT = Path(__file__).resolve().parents[1]
UI_METHODS = {
    "Button", "Checkbutton", "Radiobutton", "Menubutton",
    "add_command", "add_cascade", "add_checkbutton", "add_radiobutton",
    "heading", "add",  # ttk.Notebook.add(..., text="...") tab captions
}
UI_PARENT_PATHS = ("src/taxo/", "main.py", "taxo_app.py")

# Explicit owner-facing wording replacements. The action and route stay the same;
# only the visible label becomes clearer. A replacement is accepted only while
# the new literal action is still present with the same UI kind/count.
APPROVED_LABEL_REPLACEMENTS = {
    ("src/taxo/company_template_draft_form_ui.py", "Button", "Переглянути чернетку"):
        "Перевірити документ",
    ("src/taxo/company_template_draft_preview_ui.py", "Button", "Зберегти підготовлену чернетку"):
        "Зберегти підготовлений документ",
    ("src/taxo/company_template_draft_preview_ui.py", "Button", "Експорт DOCX…"):
        "Зберегти копію DOCX…",
    ("src/taxo/company_template_draft_preview_ui.py", "Button", "Зберегти DOCX у каталозі Taxo"):
        "Зберегти DOCX у Taxo",
    ("src/taxo/personnel_v91.py", "Button", "Табель П-5 — PDF"):
        "Зберегти…",
    ("src/taxo/personnel_v91.py", "Button", "Табель П-5 — Excel"):
        "Зберегти…",
    ("src/taxo/personnel_v91.py", "Button", "Відкрити останній PDF"):
        "Відкрити останній",
    ("src/taxo/personnel_v91.py", "Button", "Відкрити останній Excel"):
        "Відкрити останній",
    ("src/taxo/vehicle_documents_report_ui.py", "Button", "PDF"):
        "Зберегти…",
    ("src/taxo/vehicle_documents_report_ui.py", "Button", "Excel"):
        "Зберегти…",
    ("main.py", "Button", "PDF"):
        "Зберегти…",
    ("main.py", "Button", "Excel"):
        "Зберегти…",
}

# Explicit architectural moves approved by the owner-facing modularization rule.
# The old file may lose the literal action only while the same kind/label remains
# present in the named destination module.
APPROVED_ACTION_MOVES = {
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Закрити"):
        "src/taxo/stoir_documents_ui.py",
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Скасувати"):
        "src/taxo/stoir_documents_ui.py",
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Додати файл…"):
        "src/taxo/stoir_documents_ui.py",
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Відкрити вибране"):
        "src/taxo/stoir_documents_ui.py",
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Вибрати…"):
        "src/taxo/stoir_documents_ui.py",
    ("src/taxo/vehicle_maintenance_ui.py", "Button", "Додати файл"):
        "src/taxo/stoir_documents_ui.py",
}


def _method_name(call):
    func = call.func
    if isinstance(func, ast.Attribute):
        return func.attr
    if isinstance(func, ast.Name):
        return func.id
    return ""


def _literal_text(call):
    for keyword in call.keywords:
        if keyword.arg not in ("text", "label"):
            continue
        if isinstance(keyword.value, ast.Constant) and isinstance(
            keyword.value.value, str
        ):
            return keyword.value.value.strip()
    return ""


def visible_static_actions(source):
    """Collect only literal text attached directly to real UI-building calls."""
    try:
        tree = ast.parse(source)
    except (SyntaxError, TypeError):
        raise
    result = Counter()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = _method_name(node)
        if name not in UI_METHODS:
            continue
        label = _literal_text(node)
        if label:
            result[(name, label)] += 1
    return result


def removed_actions(before, after):
    """Report disappearance, even if another unrelated action still exists."""
    return before - after


def _git(*args):
    return subprocess.check_output(
        ["git", *args], cwd=str(PROJECT), stderr=subprocess.DEVNULL
    ).decode("utf-8").strip()


def _base_commit():
    try:
        head = _git("rev-parse", "HEAD")
    except (OSError, subprocess.CalledProcessError):
        return None
    try:
        base = _git("merge-base", "HEAD", "refs/remotes/origin/main")
        if base and base != head:
            return base
    except subprocess.CalledProcessError:
        pass
    try:
        return _git("rev-parse", "HEAD^")
    except subprocess.CalledProcessError:
        return None


def _source_at(revision, filename):
    try:
        return _git("show", "%s:%s" % (revision, filename))
    except subprocess.CalledProcessError:
        return None


def _is_ui_module(path):
    return path.endswith(".py") and (
        path.startswith("src/taxo/")
        or path in ("main.py", "taxo_app.py")
    )


class FullTaxoButtonSurfaceGateTests(unittest.TestCase):
    def test_source_changes_preserve_previous_visible_actions(self):
        base = _base_commit()
        if not base:
            self.skipTest("Git history is unavailable in this package")
        paths = _git("diff", "--no-renames", "--name-only", base, "HEAD")
        missing = []
        for filename in sorted(set(paths.splitlines())):
            if not _is_ui_module(filename):
                continue
            old = _source_at(base, filename)
            if old is None:  # Newly added source has no prior UI to preserve.
                continue
            new_path = PROJECT / filename
            new = new_path.read_text(encoding="utf-8") if new_path.is_file() else ""
            new_actions = visible_static_actions(new) if new else Counter()
            for (kind, label), count in removed_actions(
                visible_static_actions(old),
                new_actions,
            ).items():
                replacement = APPROVED_LABEL_REPLACEMENTS.get(
                    (filename, kind, label)
                )
                if replacement and new_actions[(kind, replacement)] >= count:
                    continue
                moved_to = APPROVED_ACTION_MOVES.get(
                    (filename, kind, label)
                )
                if moved_to:
                    target_path = PROJECT / moved_to
                    target_source = (
                        target_path.read_text(encoding="utf-8")
                        if target_path.is_file() else ""
                    )
                    target_actions = (
                        visible_static_actions(target_source)
                        if target_source else Counter()
                    )
                    if target_actions[(kind, label)] >= count:
                        continue
                missing.append("%s: %s %r x%d" % (filename, kind, label, count))
        self.assertEqual(
            missing, [],
            "User-visible actions disappeared since Git base. Restore them, "
            "or document an explicitly approved replacement route and "
            "update this safeguard intentionally:\n" + "\n".join(missing),
        )

    def test_approved_label_replacement_is_explicit_and_same_action_kind(self):
        key = (
            "src/taxo/company_template_draft_form_ui.py",
            "Button",
            "Переглянути чернетку",
        )
        self.assertEqual(
            APPROVED_LABEL_REPLACEMENTS[key],
            "Перевірити документ",
        )
        self.assertEqual(
            visible_static_actions(
                'ttk.Button(parent, text="Перевірити документ", command=preview)'
            )[("Button", "Перевірити документ")],
            1,
        )

    def test_approved_action_move_is_explicit_and_same_action(self):
        key = (
            "src/taxo/vehicle_maintenance_ui.py",
            "Button",
            "Додати файл…",
        )
        self.assertEqual(
            APPROVED_ACTION_MOVES[key],
            "src/taxo/stoir_documents_ui.py",
        )
        target = (
            PROJECT / "src/taxo/stoir_documents_ui.py"
        ).read_text(encoding="utf-8")
        self.assertGreaterEqual(
            visible_static_actions(target)[("Button", "Додати файл…")],
            1,
        )

    def test_negative_mutation_catches_removed_button_and_menu(self):
        before = visible_static_actions(
            'ttk.Button(parent, text="Зберегти", command=save)\n'
            'menu.add_command(label="Експорт", command=export)\n'
        )
        after = visible_static_actions(
            'ttk.Button(parent, text="Зберегти", command=save)\n'
        )
        self.assertEqual(
            removed_actions(before, after),
            Counter({("add_command", "Експорт"): 1}),
        )

    def test_negative_mutation_catches_disappearing_notebook_tab(self):
        before = visible_static_actions(
            'book.add(tab_a, text="Накази")\n'
            'book.add(tab_b, text="Учасники / ТЗ")\n'
        )
        after = visible_static_actions(
            'book.add(tab_a, text="Накази")\n'
        )
        self.assertEqual(
            removed_actions(before, after),
            Counter({("add", "Учасники / ТЗ"): 1}),
        )

    def test_negative_mutation_catches_button_that_is_renamed(self):
        before = visible_static_actions(
            'ttk.Button(parent, text="Керувати парами", command=edit)'
        )
        after = visible_static_actions(
            'ttk.Button(parent, text="Невідомо", command=edit)'
        )
        self.assertEqual(
            removed_actions(before, after),
            Counter({("Button", "Керувати парами"): 1}),
        )


if __name__ == "__main__":
    unittest.main()
