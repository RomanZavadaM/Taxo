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


if __name__ == "__main__":
    unittest.main()
