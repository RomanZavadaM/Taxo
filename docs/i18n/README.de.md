# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 kanonische Dateien, exakte Produktquelle `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, 8 kanonische Dateien, exaktes unveränderliches Produkt-/Tag-Ziel `a4e135f5a620b131d981649090dd31f7da731103`. Exact-Source START bestand 1823/1823; Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich; Publisher #46495365505 war erfolgreich.

**Stable / Latest bleibt v10.26-r4.** r8 dient zur Prüfung real gespeicherter STOIR-Dokumente zu Wartungs-/Reparaturereignissen im gemeinsamen Dokumentenkatalog; die Stable-Download-Links bleiben absichtlich bei r4.

## Neu in r8

r8 ergänzt einen echten, vom STOIR-Domain besessenen Dateibereich für Dateien, die der Benutzer an ein bereits gespeichertes Wartungs-/Reparaturereignis anhängt: Akt, Protokoll/Befund, Rechnung/Lieferschein, Foto der Arbeiten/des Zustands oder anderes STOIR-Dokument. Bytes werden nach `Data/STOIRDocuments` kopiert; Metadaten und stabile Dokument-ID liegen in der bestehenden Hauptdatenbanktabelle `vehicle_maintenance_documents`. Die ursprüngliche ausgewählte Datei wird weder verschoben noch gelöscht.

Der gemeinsame Katalog erhält genau eine neue schreibgeschützte Quelle `stoir_document`. „Auswahl öffnen“ öffnet die geprüfte gespeicherte Datei; **„Zur Quelle“** öffnet STOIR mit dem exakten Fahrzeug und Ereignisdatensatz. „Meine Ordner“ speichert nur `stoir_document:<id>`. Die vollständige Workspace-Sicherung/Wiederherstellung nimmt diese Dateien auf und prüft Größe/SHA-256.

Generierte Dateien in `Output` — Fahrtenblätter, Tätigkeitsnachweise, Berichte, Pläne und ähnliche PDF/DOCX-Ausgaben — werden nicht allein deshalb zu Katalogquellen. OTK-Protokolle bleiben Fahrzeugdokumente; zurückgeführte Papierscans bleiben DocumentVault-Daten; Anhänge zu Reparaturanfragen sind nicht Teil dieses r8-Slices.

OCR/AI bleibt ANALYZE → PROPOSE → REVIEW vor einem ausdrücklichen APPLY. Kein automatisches APPLY, keine automatische Dubletten-Zusammenführung und keine physische Neuordnung der Quelldateien.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
