# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 kanonische Dateien, exakte Produktquelle `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), prerelease=true, 8 kanonische Dateien, exaktes unveränderliches Produkt-/Tag-Ziel `c2e3b26c0c7a172ce697886930f8a5135eebe722`. Exact-Source START bestand 1831/1831; Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich; Publisher #46610755341 war erfolgreich.

**Stable / Latest bleibt v10.26-r4.** r9 dient zur Prüfung realer Fotos/Dokumente, die exakten STOIR-Reparatur-/Defektmeldungen zugeordnet sind; die Stable-Download-Links bleiben bei r4.

## Neu in r9

r9 ergänzt einen source-owned Dateibereich für exakte Reparaturanfragen: Schadensfotos, Defektakte/-liste, Diagnose/Befund, Kostenvoranschlag/Rechnung und andere Anfragedokumente. Bytes liegen unter `Data/STOIRDocuments/request_<request_id>`; Metadaten und stabile IDs liegen in der bestehenden Hauptdatenbanktabelle `vehicle_repair_request_documents`. Originaldateien werden kopiert, nicht verschoben oder gelöscht.

Der Katalog erhält die read-only Quelle `stoir_request_document`. „Auswahl öffnen“ öffnet die geprüfte Datei; **„Zur Quelle“** öffnet das exakte Fahrzeug und die exakte Anfrage. „Meine Ordner“ speichert nur `stoir_request_document:<id>`. Backup/Restore umfasst und prüft diese Dateien.

r9 setzt die Modularisierung fort: Storage in `stoir_request_documents.py`, STOIR-Dateidialoge in `stoir_documents_ui.py`, eigener Feature-Anschluss. `main.py` änderte nur die Versionsnummer; das große Wartungs-UI wurde kleiner.

Generierte `Output`-Dateien werden weiterhin nicht allein durch ihre Existenz zu Katalogquellen. OCR/AI bleibt ANALYZE → PROPOSE → REVIEW vor einem ausdrücklichen APPLY.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
