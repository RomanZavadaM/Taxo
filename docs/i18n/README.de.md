# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), 8 kanonische Dateien, exakte Produktquelle `2aed24532792c5c94a6a235ab69961891f1e30da`, prerelease=false, GitHub Latest. Exact-Source START bestand 1839/1839; Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich.

**Current Test:** Nach der Stable-Promotion gibt es keinen separaten neueren Test-Release. Die nächste freie Entwicklungsrevision ist 10.27-r2 und wurde noch nicht veröffentlicht.

**Stable / Latest ist jetzt v10.27-r1.** Die vorherige Stable v10.26-r4 bleibt als unveränderlicher Rollback-Checkpoint erhalten.

## Änderungen in r1

r1 führt eine verhaltensneutrale Extraktion aus: `waybill_date_range_label` und `waybill_time_label` wurden aus `main.py` nach `src/taxo/waybill_datetime.py` verschoben. `main.py` wurde von 15.617 auf 15.597 Zeilen verkleinert. Die bisherigen `main.<function>`-Namen bleiben per Import/Re-Export verfügbar.

Datenbankschema, Plan/Ist, Storage und Benutzerdaten ändern sich in r1 nicht. Die vorherige r10-Extraktion von Kilometerzähler/Fahrleistung bleibt in `src/taxo/waybill_odometer.py`; Dokumentkatalog und source-owned Dokumentfunktionen bleiben unverändert.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
