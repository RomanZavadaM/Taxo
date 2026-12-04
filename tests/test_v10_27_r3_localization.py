# -*- coding: utf-8 -*-
"""Taxo 10.27-r3 localization guards."""
from __future__ import annotations

import ast
import inspect
import os
import subprocess
import sys
import unittest
from pathlib import Path

import main
import localization
import localization_catalogs

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ("uk", "en", "de", "es", "fr", "ko", "ja", "zh-CN")


class LocalizationR3Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.27-r10")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r10\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r4\n")

    def test_all_project_locales_are_built_in(self):
        self.assertEqual(localization_catalogs.SUPPORTED_LOCALES, EXPECTED)
        self.assertEqual(tuple(localization.LANGUAGE_NAMES), EXPECTED)
        for locale in EXPECTED:
            self.assertTrue(localization.LANGUAGE_NAMES[locale])
            self.assertIn(locale, localization_catalogs.CATALOGS)

    def test_core_navigation_has_real_translation_in_every_non_uk_locale(self):
        samples = (
            "Працівники", "Табель обліку", "Графіки", "Транспорт",
            "Маршрути", "Документи", "Тахограф", "Звіти", "Налаштування",
            "Підтвердження діяльності",
        )
        for locale in EXPECTED[1:]:
            for source in samples:
                rendered = localization.tr(source, locale)
                self.assertNotEqual(rendered, source, (locale, source))
                self.assertFalse(localization.contains_ukrainian(rendered), (locale, source, rendered))

    def test_canonical_business_choices_are_not_rewritten_by_catalog_data(self):
        # Runtime translation is display-only; source constants remain the
        # exact canonical values used by historical SQLite/settings contracts.
        self.assertEqual(main.WORK_MODE_LABELS[main.WORK_MODE_TACHO], "Маршрут — план керування")
        self.assertEqual(main.DEFAULT_TRANSPORT_PROFILE, "Регулярні пасажирські перевезення")
        self.assertIn("Відсутність / відпочинок", main.ACTIVITIES.values())
        self.assertIn("Робота", main.DAY_TYPES)

    def test_canonical_choice_dictionaries_have_display_translation(self):
        targets = {
            "work_regime.py": ("REGIME_LABELS", "PERIOD_LABELS"),
            "operations_orders.py": (
                "ORDER_STATUS_LABELS",
                "ORDER_TYPE_LABELS",
                "ORDER_SERIES_LABELS",
                "ORDER_GROUP_LABELS",
            ),
            "vehicle_documents.py": ("DOCUMENT_TYPES",),
            "stoir_documents.py": ("DOCUMENT_KINDS",),
            "vehicle_maintenance.py": (
                "PROFILE_LABELS",
                "REQUEST_STATUS_LABELS",
                "REQUEST_PRIORITY_LABELS",
            ),
            "employee_document_register.py": ("STATE_LABELS", "SOURCE_LABELS"),
            "template_library_service.py": (
                "CATEGORY_LABELS",
                "DOCUMENT_KIND_LABELS",
                "STATUS_LABELS",
            ),
            "military_transport_2026.py": (
                "STATUS_LABELS",
                "READINESS_LABELS",
                "ORDER_LABELS",
                "ORDER_STATUS_LABELS",
                "ACTION_LABELS",
                "EVENT_LABELS",
            ),
            "military_accounting_2026.py": ("ACTION_LABELS", "RECONCILIATION_LABELS"),
        }
        for filename, names in targets.items():
            tree = ast.parse((ROOT / "src" / "taxo" / filename).read_text("utf-8"))
            found = {}
            for node in tree.body:
                if not isinstance(node, ast.Assign):
                    continue
                for target in node.targets:
                    if not isinstance(target, ast.Name) or target.id not in names:
                        continue
                    if isinstance(node.value, ast.Dict):
                        values = tuple(
                            value.value
                            for value in node.value.values
                            if isinstance(value, ast.Constant) and isinstance(value.value, str)
                        )
                    elif isinstance(node.value, (ast.Tuple, ast.List, ast.Set)):
                        values = tuple(
                            value.value
                            for value in node.value.elts
                            if isinstance(value, ast.Constant) and isinstance(value.value, str)
                        )
                    else:
                        values = ()
                    found[target.id] = values
            self.assertEqual(set(found), set(names), filename)
            for values in found.values():
                self.assertTrue(values, (filename, names))
                for source in values:
                    if not localization.contains_ukrainian(source):
                        continue
                    for locale in EXPECTED[1:]:
                        rendered = localization.tr(source, locale)
                        self.assertNotEqual(rendered, source, (filename, locale, source))
                        self.assertFalse(
                            localization.contains_ukrainian(rendered),
                            (filename, locale, source, rendered),
                        )

    def test_personnel_absence_choices_have_display_translation_in_all_locales(self):
        tree = ast.parse((ROOT / "src" / "taxo" / "personnel_v91.py").read_text("utf-8"))
        absence_types = None
        for node in tree.body:
            if not isinstance(node, ast.Assign):
                continue
            if any(isinstance(target, ast.Name) and target.id == "ABSENCE_TYPES" for target in node.targets):
                absence_types = ast.literal_eval(node.value)
                break
        self.assertIsNotNone(absence_types)
        self.assertGreater(len(absence_types), 20)
        for source in absence_types:
            self.assertEqual(localization.tr(source, "uk"), source)
            for locale in EXPECTED[1:]:
                rendered = localization.tr(source, locale)
                self.assertNotEqual(rendered, source, (locale, source))
                self.assertFalse(
                    localization.contains_ukrainian(rendered),
                    (locale, source, rendered),
                )

    def test_combobox_adapter_maps_display_back_to_canonical(self):
        mapping = localization._choice_mapping([
            "Регулярні пасажирські перевезення",
            "Міжнародні вантажні перевезення",
        ])
        old = localization.current_locale()
        try:
            localization.set_locale("de")
            mapping = localization._choice_mapping([
                "Регулярні пасажирські перевезення",
                "Міжнародні вантажні перевезення",
            ])
            self.assertIsNotNone(mapping)
            self.assertEqual(
                mapping["display_to_canonical"]["Linienpersonenverkehr"],
                "Регулярні пасажирські перевезення",
            )
            self.assertEqual(
                mapping["canonical_to_display"]["Міжнародні вантажні перевезення"],
                "Internationaler Güterverkehr",
            )
        finally:
            localization.set_locale(old)

    def test_catalog_rows_are_complete_and_nonempty(self):
        rows = localization_catalogs.TRANSLATION_ROWS
        self.assertTrue(rows)
        failures = []
        for index, row in enumerate(rows, start=1):
            if len(row) != 8:
                failures.append((index, "width", len(row)))
                continue
            for column, value in enumerate(row):
                if not isinstance(value, str) or not value.strip():
                    failures.append((index, column, value))
        self.assertEqual(failures, [], "incomplete localization rows: " + repr(failures[:80]))

    def test_critical_controls_are_translated_in_every_non_uk_locale(self):
        critical = ("Зберегти", "Скасувати", "Закрити", "Вихід")
        for source in critical:
            for locale in localization_catalogs.SUPPORTED_LOCALES[1:]:
                rendered = localization.tr(source, locale)
                self.assertNotEqual(rendered, source, (source, locale))
                self.assertFalse(localization.contains_ukrainian(rendered), (source, locale, rendered))

    def test_localization_catalog_source_keys_are_unique(self):
        rows = localization_catalogs.TRANSLATION_ROWS
        sources = [row[0] for row in rows]
        duplicates = sorted({source for source in sources if sources.count(source) > 1})
        self.assertEqual(duplicates, [], "duplicate localization source keys: " + repr(duplicates))

    def test_dynamic_phrase_fragments_translate_before_runtime_values(self):
        old = localization.current_locale()
        try:
            localization.set_locale("en")
            rendered = localization.tr(
                "Бланк №123 повністю видалено. Файлів стерто: 4."
            )
            self.assertNotRegex(rendered, r"[А-Яа-яІіЇїЄєҐґ]")
            self.assertIn("123", rendered)
            self.assertIn("4", rendered)
        finally:
            localization.set_locale(old)

    def test_permanent_delete_prompt_uses_localized_confirmation_token(self):
        expected = {
            "en": "DELETE",
            "de": "LÖSCHEN",
            "es": "ELIMINAR",
            "fr": "SUPPRIMER",
            "ko": "삭제",
            "ja": "削除",
            "zh-CN": "删除",
        }
        for locale, token in expected.items():
            prompt = localization.tr(
                "Для остаточного видалення введіть слово ВИДАЛИТИ:",
                locale,
            )
            self.assertIn(token, prompt)
            self.assertEqual(localization.tr("ВИДАЛИТИ", locale), token)

    def test_combobox_adapter_does_not_translate_arbitrary_user_data(self):
        old = localization.current_locale()
        try:
            localization.set_locale("de")
            mapping = localization._choice_mapping([
                "Регулярні пасажирські перевезення",
                "Сервіс Транспорт",
                "Іван Іваненко",
            ])
            self.assertIsNotNone(mapping)
            self.assertEqual(
                mapping["canonical_to_display"]["Регулярні пасажирські перевезення"],
                "Linienpersonenverkehr",
            )
            self.assertEqual(
                mapping["canonical_to_display"]["Сервіс Транспорт"],
                "Сервіс Транспорт",
            )
            self.assertEqual(
                mapping["canonical_to_display"]["Іван Іваненко"],
                "Іван Іваненко",
            )
        finally:
            localization.set_locale(old)

    def test_start_package_guards_localization_modules(self):
        start = (ROOT / "START.bat").read_text("utf-8")
        for path in (
            "src\\taxo\\localization.py",
            "src\\taxo\\localization_catalogs.py",
            "src\\taxo\\localization_feature.py",
        ):
            self.assertIn(path, start)

    def test_installer_declares_eight_languages_and_localized_custom_messages(self):
        iss = (ROOT / "packaging" / "installer" / "Taxo.iss").read_text("utf-8")
        expected = {
            "uk": r"Ukrainian.isl",
            "en": r"Default.isl",
            "de": r"German.isl",
            "es": r"Spanish.isl",
            "fr": r"French.isl",
            "ko": r"Korean.isl",
            "ja": r"Japanese.isl",
            "zhcn": r"ChineseSimplified.isl",
        }
        for name, messages in expected.items():
            self.assertIn('Name: "%s"' % name, iss)
            self.assertIn(messages, iss)
        self.assertIn("{cm:CreateDesktopIcon}", iss)
        self.assertIn("{cm:AdditionalIcons}", iss)
        self.assertIn("{cm:LaunchProgram,{#MyAppName}}", iss)

    def test_current_documentation_tree_exists_for_every_non_uk_locale(self):
        relative = (
            "README.md",
            "SYSTEM_OVERVIEW.md",
            "PRODUCT_STATUS.md",
            "DATA_MODEL_AND_STORAGE.md",
            "DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md",
            "LEGAL_AND_COPYRIGHT.md",
            "guides/QUICK_START.md",
            "guides/USER_MANUAL.md",
            "guides/ADMIN_GUIDE.md",
            "guides/PERSONNEL_GUIDE.md",
            "guides/REPORTS_GUIDE.md",
            "guides/OPERATIONS_STOIR_GUIDE.md",
            "guides/TACHOGRAPH_GUIDE.md",
            "guides/TROUBLESHOOTING.md",
        )
        for locale in EXPECTED[1:]:
            root = ROOT / "docs" / "i18n" / locale
            for item in relative:
                path = root / item
                self.assertTrue(path.is_file(), (locale, item))
                content = path.read_text("utf-8")
                self.assertGreater(len(content.strip()), 300, (locale, item))
        root_readme = (ROOT / "README.md").read_text("utf-8")
        self.assertIn("docs/i18n/README.zh-CN.md", root_readme)
        index = (ROOT / "docs" / "i18n" / "README.md").read_text("utf-8")
        self.assertIn("README.zh-CN.md", index)

    def test_cjk_documentation_and_catalog_are_utf8_visible(self):
        samples = {
            "ko": "한국어",
            "ja": "日本語",
            "zh-CN": "简体中文",
        }
        for locale, marker in samples.items():
            readme = (ROOT / "docs" / "i18n" / locale / "README.md").read_text("utf-8")
            self.assertIn(marker if locale != "zh-CN" else "简体中文", readme)
            self.assertEqual(localization.tr("Налаштування", locale), {
                "ko": "설정",
                "ja": "設定",
                "zh-CN": "设置",
            }[locale])

    def test_runtime_widget_translation_and_canonical_combobox_in_subprocess(self):
        script = r'''
import tkinter as tk
from tkinter import ttk
import localization

localization.install_tk_localization("zh-CN")
root = tk.Tk()
root.withdraw()
button = ttk.Button(root, text="Зберегти")
assert button.cget("text") == "保存", button.cget("text")
var = tk.StringVar(value="Регулярні пасажирські перевезення")
combo = ttk.Combobox(
    root,
    textvariable=var,
    state="readonly",
    values=("Регулярні пасажирські перевезення", "Міжнародні вантажні перевезення"),
)
raw_values = str(combo.tk.call(combo._w, "cget", "-values"))
assert "定期客运" in raw_values, raw_values
assert combo.get() == "Регулярні пасажирські перевезення", combo.get()
combo.set("Міжнародні вантажні перевезення")
assert combo.get() == "Міжнародні вантажні перевезення", combo.get()
assert var.get() == "Міжнародні вантажні перевезення", var.get()
root.destroy()
'''
        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "src" / "taxo") + os.pathsep + env.get("PYTHONPATH", "")
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=str(ROOT),
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.assertEqual(result.returncode, 0, result.stdout + "\n" + result.stderr)

    def test_cjk_unicode_widget_smoke_all_locales_in_subprocess(self):
        script = r'''
import tkinter as tk
from tkinter import ttk
import localization

root = tk.Tk()
root.withdraw()
expected = {
    "ko": "저장",
    "ja": "保存",
    "zh-CN": "保存",
}
for locale, value in expected.items():
    localization.set_locale(locale)
    button = ttk.Button(root, text=localization.tr("Зберегти"))
    assert button.cget("text") == value, (locale, button.cget("text"))
    encoded = button.cget("text").encode("utf-8")
    assert encoded.decode("utf-8") == value
    button.destroy()
root.destroy()
'''
        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "src" / "taxo") + os.pathsep + env.get("PYTHONPATH", "")
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=str(ROOT),
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.assertEqual(result.returncode, 0, result.stdout + "\n" + result.stderr)

    def test_runtime_is_initialized_before_app_construction(self):
        source = (ROOT / "taxo_app.py").read_text("utf-8")
        init_pos = source.index('install_tk_localization(core.get_setting("ui_language", "uk"))')
        app_pos = source.index("app = App()", init_pos)
        self.assertLess(init_pos, app_pos)
        feature = (ROOT / "src" / "taxo" / "feature_layers.py").read_text("utf-8")
        self.assertIn('FeatureLayer("v1027-r3-localization"', feature)


    def test_language_selector_persists_only_ui_language_setting(self):
        feature_source = (ROOT / "src" / "taxo" / "localization_feature.py").read_text("utf-8")
        self.assertIn("set_setting", feature_source)
        self.assertIn('"ui_language"', feature_source)
        self.assertIn("locale_from_language_name", feature_source)
        self.assertIn("language_choices", feature_source)

    def test_localization_layer_has_no_output_or_database_dependencies(self):
        source = (ROOT / "src" / "taxo" / "localization.py").read_text("utf-8")
        forbidden = (
            "sqlite3", "openpyxl", "python-docx", "docx", "reportlab",
            "DB_PATH", "OUTPUT_DIR", "shutil.copy", "shutil.move",
        )
        for token in forbidden:
            self.assertNotIn(token, source, token)

    def test_localized_document_trees_are_distinct(self):
        relative = (
            "README.md",
            "SYSTEM_OVERVIEW.md",
            "PRODUCT_STATUS.md",
            "DATA_MODEL_AND_STORAGE.md",
            "DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md",
            "LEGAL_AND_COPYRIGHT.md",
            "guides/QUICK_START.md",
            "guides/USER_MANUAL.md",
            "guides/ADMIN_GUIDE.md",
            "guides/PERSONNEL_GUIDE.md",
            "guides/REPORTS_GUIDE.md",
            "guides/OPERATIONS_STOIR_GUIDE.md",
            "guides/TACHOGRAPH_GUIDE.md",
            "guides/TROUBLESHOOTING.md",
        )
        bodies = {}
        for locale in EXPECTED[1:]:
            root = ROOT / "docs" / "i18n" / locale
            bodies[locale] = "\n".join((root / item).read_text("utf-8") for item in relative)
        self.assertEqual(len(set(bodies.values())), len(bodies))
        for locale, body in bodies.items():
            self.assertNotEqual(body, bodies["en"] if locale != "en" else bodies["de"])



if __name__ == "__main__":
    unittest.main()
