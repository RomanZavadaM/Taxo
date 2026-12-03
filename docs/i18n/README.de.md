# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), 8 kanonische Dateien, exakte Produktquelle `2aed24532792c5c94a6a235ab69961891f1e30da`, prerelease=false, GitHub Latest. Exact-Source START bestand 1839/1839; Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich.

**Current Test:** [Taxo 10.27-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r4), 8 kanonische Dateien, exakte Produktquelle `10ee33ff66d8f79757ab40291ea7f709951421bb`, prerelease=true, draft=false. START 1876/1876, Windows, Windows 7, macOS Intel/ARM sowie Windows/Win7 Defender/Integrität waren erfolgreich; Publisher #47074674630 war erfolgreich. Stable/Latest bleibt v10.27-r1.

**Stable / Latest ist jetzt v10.27-r1.** Die vorherige Stable v10.26-r4 bleibt als unveränderlicher Rollback-Checkpoint erhalten.

## Änderungen in r4

r4 härtet **Anordnungen → Teilnehmer / Fahrzeuge** ab. Vor dem Speichern einer Rolle oder Notiz prüft Taxo die aktive Anordnung erneut. Wenn sich die Auswahl im Register bei geöffnetem Bearbeitungsdialog geändert hat, verweigert der alte Dialog das Schreiben, lässt die ursprüngliche Zeile unverändert und fordert zum erneuten Öffnen der Bearbeitung auf. Die vorhandene Regression deckt bereits Hinzufügen/Suche/Bearbeiten/Entfernen/erneutes Öffnen/Preview/DOCX/PDF/JPG und Backup→Restore ab. Issue #553 bleibt bis zur manuellen Abnahme durch den Eigentümer offen.

## Änderungen in r2

r2 ändert das Verhalten nicht: `parse_attestation_period` und `format_attestation_period` wurden aus `main.py` nach `src/taxo/attestation_period.py` verschoben. `main.py` wurde von 15.597 auf 15.579 Zeilen reduziert. Der Routen-Parser wurde nicht verschoben und die gemeinsame `time_to_minutes`-Logik nicht dupliziert.

## Änderungen in r1

r1 führt eine verhaltensneutrale Extraktion aus: `waybill_date_range_label` und `waybill_time_label` wurden aus `main.py` nach `src/taxo/waybill_datetime.py` verschoben. `main.py` wurde von 15.617 auf 15.597 Zeilen verkleinert. Die bisherigen `main.<function>`-Namen bleiben per Import/Re-Export verfügbar.

Datenbankschema, Plan/Ist, Storage und Benutzerdaten ändern sich in r1 nicht. Die vorherige r10-Extraktion von Kilometerzähler/Fahrleistung bleibt in `src/taxo/waybill_odometer.py`; Dokumentkatalog und source-owned Dokumentfunktionen bleiben unverändert.

## Sprachunterstützung

Taxo 10.27-r4 bietet die Programmoberfläche auf **Ukrainisch, Englisch, Deutsch, Spanisch, Französisch, Koreanisch, Japanisch und vereinfachtem Chinesisch**. Die Sprachauswahl befindet sich im Programmmenü; die Auswahl wird gespeichert und nach einem Neustart von Taxo wirksam.

Ukrainisch bleibt die kanonische Sprache der gespeicherten Geschäftswerte. Die Lokalisierung betrifft nur die Anzeige und schreibt keine SQLite-Werte, Plan/Ist-Daten oder Benutzerdateien um. Die Installer für Windows und Windows 7 unterstützen dieselben acht Sprachen. Die aktuelle Benutzer- und Administrationsdokumentation wird in allen Projektsprachen gepflegt.

## Download — Stable 10.27-r1

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/Taxo_v10_27_candidate_r1_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.27-r1/SHA256SUMS_v10_27_r1.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

[Deutsche Dokumentation](de/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
