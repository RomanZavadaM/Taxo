# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 kanonische Dateien, exakte Produktquelle `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, 8 kanonische Dateien, exaktes unveränderliches Produkt-/Tag-Ziel `8fd14f9a1fea053176e7d71422e79eb95cea7b90`. Exact-Source START bestand 1835/1835; Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich; Publisher #46639423269 war erfolgreich.

**Stable / Latest bleibt v10.26-r4.** r10 ist der erste verhaltensneutrale Architektur-Schritt aus Issue #290; die Stable-Download-Links bleiben bewusst bei r4.

## Neu in r10

r10 fügt keine neue Geschäftslogik hinzu. Der zusammenhängende Block für Kilometerzähler/Fahrleistung des Fahrtenblatts wurde aus dem monolithischen `main.py` nach `src/taxo/waybill_odometer.py` verschoben.

- `main.py`: 15.738 → 15.617 Zeilen;
- das Modul übernimmt Parsing von Kilometerstand/Planstrecke, Prognose/Anzeige, Konsistenzwarnungen und Speichern/Lesen der Fahrtenblatt-Werte;
- bestehende `main.<function>`-Namen bleiben über Kompatibilitätsimporte verfügbar;
- das neue Modul hängt weder von Tk noch von `main` ab;
- ein Regression-Guard schützt Ownership und ein No-Growth-Budget nach dem Extraction;
- Schema, Plan/Fakt, Benutzerdaten, Backups und Stable bleiben unverändert.

Issue #289 ist nach einem neuen post-r9 Inventory als abgeschlossen geschlossen. Generierte `Output`-Dateien werden weiterhin nicht allein durch ihre Existenz zu Katalogquellen. OCR/AI bleibt ANALYZE → PROPOSE → REVIEW vor einem ausdrücklichen APPLY.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
