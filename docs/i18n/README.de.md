# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Wartung, Berichte und Sicherungen.

## Aktuelle Version

**Stable / Latest: [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8 Dateien, exakte Produktquelle `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test: [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).** 8 Dateien, exakte Produktquelle `9bc49065483b26a58064ce6f632bc82751018504`, prerelease=true. r3 verlangt eine gespeicherte TCC-Zuordnung, die am Datum der Meldung gültig ist, und blockiert PDF/XLSX für eigene/bilanzierte Fahrzeuge ohne zugeordneten Fahrer/Mitarbeiter. Issue #710 bleibt bis zur manuellen Abnahme offen. Vorheriger Stable-/Rollback-Stand: [Taxo 10.26-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r1).

10.26-r2 hält die TCC-Zuordnung Mitarbeiter↔Fahrzeug von der betrieblichen Fahrerzuordnung getrennt. Gültigkeitszeitraum und Notiz einer bestehenden TCC-Zuordnung können nun über **„Bearbeiten…“** oder Doppelklick direkt geändert werden, ohne Löschen und erneutes Hinzufügen; überlappende Zeiträume bleiben gesperrt.

## Downloads

Stable: [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## Daten und Dokumentation

Datenbanken und Dokumente in einem separaten Arbeitsordner speichern und vor Updates sichern. [Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md).

Die Entwicklung beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
