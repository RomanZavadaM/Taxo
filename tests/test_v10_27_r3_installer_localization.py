# -*- coding: utf-8 -*-
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LANGUAGE_MARKERS = {
    "uk": (r"Ukrainian", r"uk[-_]UA", r"LANG_UKRAINIAN"),
    "en": (r"English", r"en[-_]US", r"LANG_ENGLISH"),
    "de": (r"German", r"de[-_]DE", r"LANG_GERMAN"),
    "es": (r"Spanish", r"es[-_]ES", r"LANG_SPANISH"),
    "fr": (r"French", r"fr[-_]FR", r"LANG_FRENCH"),
    "ko": (r"Korean", r"ko[-_]KR", r"LANG_KOREAN"),
    "ja": (r"Japanese", r"ja[-_]JP", r"LANG_JAPANESE"),
    "zh-CN": (
        r"ChineseSimplified",
        r"Chinese[ _-]?Simplified",
        r"zh[-_]CN",
        r"LANG_SIMPCHINESE",
    ),
}


class InstallerLocalizationCoverageTests(unittest.TestCase):
    def test_installer_sources_offer_every_project_language(self):
        sources = list(ROOT.rglob("*.iss")) + list(ROOT.rglob("*.nsi"))
        self.assertTrue(
            sources,
            "No Inno Setup/NSIS installer source found; installer localization cannot be audited.",
        )
        text = "\n".join(
            path.read_text(encoding="utf-8", errors="ignore")
            for path in sources
        )
        missing = []
        for locale, markers in LANGUAGE_MARKERS.items():
            if not any(re.search(marker, text, flags=re.IGNORECASE) for marker in markers):
                missing.append(locale)
        self.assertFalse(
            missing,
            "Installer is missing project languages: " + ", ".join(missing),
        )



    def test_installer_custom_messages_are_complete_for_declared_languages(self):
        sources = list(ROOT.rglob("*.iss"))
        self.assertTrue(sources, "No Inno Setup source found.")
        project_locales = {
            "uk": {"uk", "ukrainian"},
            "en": {"en", "english"},
            "de": {"de", "german"},
            "es": {"es", "spanish"},
            "fr": {"fr", "french"},
            "ko": {"ko", "korean"},
            "ja": {"ja", "japanese"},
            "zh-CN": {"zh-cn", "zh_cn", "chinesesimplified", "chinese_simplified"},
        }
        aliases = {
            alias.lower(): locale
            for locale, names in project_locales.items()
            for alias in names
        }
        missing = []
        unscoped = []
        for source in sources:
            text = source.read_text(encoding="utf-8", errors="ignore")
            for section in ("CustomMessages", "Messages"):
                match = re.search(
                    rf"(?ms)^\\[{re.escape(section)}\\]\\s*$"
                    rf"(.*?)(?=^\\[[^\\]]+\\]\\s*$|\\Z)",
                    text,
                )
                if not match:
                    continue
                keys = {}
                for raw in match.group(1).splitlines():
                    line = raw.strip()
                    if not line or line.startswith(";") or "=" not in line:
                        continue
                    lhs = line.split("=", 1)[0].strip()
                    if "." not in lhs:
                        # Unscoped custom text is language-independent and may be
                        # technical; only flag it when the same key is also
                        # localized somewhere in this section.
                        unscoped.append((source.name, section, lhs))
                        continue
                    prefix, key = lhs.split(".", 1)
                    locale = aliases.get(prefix.strip().lower())
                    if locale:
                        keys.setdefault(key.strip(), set()).add(locale)
                for key, locales in keys.items():
                    absent = sorted(set(project_locales) - locales)
                    if absent:
                        missing.append((source.name, section, key, absent))
        self.assertFalse(
            missing,
            "Installer localized messages are incomplete: " + repr(missing),
        )


    def test_simplified_chinese_installer_messages_are_vendored_and_complete(self):
        iss = (ROOT / "packaging" / "installer" / "Taxo.iss").read_text(encoding="utf-8")
        chinese = ROOT / "packaging" / "installer" / "ChineseSimplified.isl"
        license_file = ROOT / "packaging" / "installer" / "INNO_SETUP_LICENSE.txt"
        self.assertTrue(chinese.is_file(), "Vendored Simplified Chinese Inno Setup messages are missing.")
        self.assertTrue(license_file.is_file(), "Vendored Inno Setup license is missing.")
        self.assertIn("Inno Setup License", license_file.read_text(encoding="utf-8-sig"))
        text = chinese.read_text(encoding="utf-8-sig")
        self.assertIn('Name: "zhcn"; MessagesFile: "ChineseSimplified.isl"', iss)
        self.assertIn("LanguageName=简体中文", text)
        self.assertIn("LanguageID=$0804", text)
        self.assertIn("[Messages]", text)
        self.assertIn("[CustomMessages]", text)
        self.assertIn("ButtonInstall=安装", text)
        self.assertIn("WizardSelectDir=选择目标位置", text)
        self.assertIn("WizardInstalling=正在安装", text)
        self.assertIn("ConfirmUninstall=", text)
        self.assertGreater(len(text.splitlines()), 350)

    def test_installer_has_no_unscoped_ukrainian_custom_text(self):
        uk = re.compile(r"[А-Яа-яІіЇїЄєҐґ]")
        failures = []
        for source in ROOT.rglob("*.iss"):
            text = source.read_text(encoding="utf-8", errors="ignore")
            for section in ("CustomMessages", "Messages"):
                match = re.search(
                    rf"(?ms)^\\[{re.escape(section)}\\]\\s*$"
                    rf"(.*?)(?=^\\[[^\\]]+\\]\\s*$|\\Z)",
                    text,
                )
                if not match:
                    continue
                for number, raw in enumerate(match.group(1).splitlines(), start=1):
                    line = raw.strip()
                    if not line or line.startswith(";") or "=" not in line:
                        continue
                    lhs, value = line.split("=", 1)
                    if "." in lhs:
                        continue
                    if len(uk.findall(value)) >= 3:
                        failures.append((source.name, section, number, line))
        self.assertEqual(
            failures,
            [],
            "unscoped Ukrainian installer text would leak into other languages: "
            + repr(failures),
        )

if __name__ == "__main__":
    unittest.main()
