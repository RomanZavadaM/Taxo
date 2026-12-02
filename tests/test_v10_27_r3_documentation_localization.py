# -*- coding: utf-8 -*-
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I18N = ROOT / "docs" / "i18n"
LOCALES = ("en", "de", "es", "fr", "ko", "ja", "zh-CN")


class DocumentationLocalizationCoverageTests(unittest.TestCase):
    def test_all_localized_documentation_trees_match(self):
        trees = {}
        for locale in LOCALES:
            root = I18N / locale
            self.assertTrue(root.is_dir(), f"missing documentation locale: {locale}")
            trees[locale] = {
                path.relative_to(root).as_posix()
                for path in root.rglob("*.md")
            }
        baseline = trees["en"]
        self.assertTrue(baseline, "English localized documentation tree is empty")
        failures = {}
        for locale, files in trees.items():
            missing = sorted(baseline - files)
            extra = sorted(files - baseline)
            if missing or extra:
                failures[locale] = {"missing": missing, "extra": extra}
        self.assertEqual(failures, {}, "localized documentation trees differ: " + repr(failures))

    def test_root_readme_links_all_localized_documentation(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8", errors="ignore")
        missing = [
            locale
            for locale in LOCALES
            if f"docs/i18n/{locale}/README.md" not in readme
        ]
        self.assertEqual(
            missing,
            [],
            "root README does not link localized documentation: " + repr(missing),
        )

    def test_each_locale_has_readme_and_guides(self):
        for locale in LOCALES:
            root = I18N / locale
            self.assertTrue((root / "README.md").is_file(), locale)
            guides = list((root / "guides").glob("*.md"))
            self.assertTrue(guides, f"{locale}: no localized guides")


if __name__ == "__main__":
    unittest.main()
