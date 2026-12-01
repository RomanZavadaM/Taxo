# -*- coding: utf-8 -*-
"""Taxo 10.27-r3 localization guards."""
from __future__ import annotations

import inspect
import unittest
from pathlib import Path

import main
import localization
import localization_catalogs

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ("uk", "en", "de", "es", "fr", "ko", "ja", "zh-CN")


class LocalizationR3Tests(unittest.TestCase):
    def test_candidate_identity_and_stable_boundary(self):
        self.assertEqual(main.APP_VERSION, "10.27-r3")
        self.assertEqual((ROOT / "VERSION.txt").read_text("utf-8"), "Version: 10.27-r3\n")
        self.assertEqual((ROOT / ".release" / "full-current").read_text("utf-8"), "10.27-r3\n")
        self.assertEqual((ROOT / ".release" / "stable-current").read_text("utf-8"), "10.27-r1\n")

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

    def test_runtime_is_initialized_before_app_construction(self):
        source = (ROOT / "taxo_app.py").read_text("utf-8")
        init_pos = source.index('install_tk_localization(core.get_setting("ui_language", "uk"))')
        app_pos = source.index("app = App()", init_pos)
        self.assertLess(init_pos, app_pos)
        feature = (ROOT / "src" / "taxo" / "feature_layers.py").read_text("utf-8")
        self.assertIn('FeatureLayer("v1027-r3-localization"', feature)


if __name__ == "__main__":
    unittest.main()
