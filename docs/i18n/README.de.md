# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 kanonische Dateien, exakte Produktquelle `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, 8 kanonische Dateien, exaktes unveränderliches Produkt-/Tag-Ziel `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. Die finalen Exact-Source-Prüfungen für START, Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich; Publisher #46474095549 war erfolgreich.

**Stable / Latest bleibt v10.26-r4.** r7 dient zur Prüfung des gemeinsamen Dokumentenkatalogs einschließlich der Tachograph-Scans; die Stable-Download-Links bleiben absichtlich bei r4.

## Neu in r7

r7 ergänzt **Tachograph-Scans** als schreibgeschützte Quelle im gemeinsamen Dokumentenkatalog. Die Bytes bleiben in `Data/TachographScans`, die Metadaten gehören weiterhin der Tachograph-Datenbank, stabile Identität ist `discs.id`. „Auswahl öffnen“ öffnet den vorhandenen Scan; **„Zur Quelle“** öffnet den Tachograph-Bereich und fokussiert den exakten Datensatz, ohne automatische Erkennung zu starten oder Intervalle/Status zu verändern. „Meine Ordner“ speichert nur den logischen Schlüssel `tachograph_scan:<id>`.

Das Sicherungsmodell bleibt unverändert: die Tachograph-Datenbank wird wie bisher gesichert; Scan-Dateien werden bei aktivierter Tachograph-Scan-Option der vollständigen Sicherung aufgenommen. Unterweisungen/Anweisungen und vorbereitete Template-Ergebnisse werden nicht dupliziert, da sie bereits über PaperDocuments/DocumentVault laufen. STOIR besitzt keinen eigenen verwalteten Dateibaum; Fahrtenblatt-Dateien werden erst nach Nachweis einer exakten dauerhaften Datei↔Datensatz-Zuordnung aufgenommen.

OCR/AI bleibt bei ANALYZE → PROPOSE → REVIEW vor einem ausdrücklichen APPLY. Kein automatisches APPLY, keine automatische Dubletten-Zusammenführung und keine physische Umsortierung von Dateien.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
