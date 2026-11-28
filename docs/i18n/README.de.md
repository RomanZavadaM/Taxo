# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist eine Desktop-Anwendung für Verkehrsunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtblätter, Anordnungen, Dokumente, Wartung, Berichte und Sicherungen.

## Vorherige Stable 10.24-r3

**10.24-r3 wurde durch die ausdrückliche Entscheidung des Eigentümers am 23.11.2026 zu Stable/Latest.** Enthalten sind alle akzeptierten Funktionen aus 10.23-r4 sowie die abgeschlossene Korrespondenzlinie r1–r3: getrennte Eingangs-/Ausgangsjournale, sichere Nummerierung, kontrollierte Anhänge, Suche, Datum/Kalender, sortierbare Tabellen, Detailkarte sowie Aktionen für Neu, Antwort, Anhänge und Dokument öffnen. Ein leeres Sendedatum bedeutet nicht automatisch „gesendet“.

37 strenge Live-UI-Pfade prüfen Sichtbarkeit, Bildschirmposition, Nutzbarkeit und Aktivierung. START, Windows, Windows 7 und macOS Intel/Apple Silicon waren erfolgreich; Windows/Win7 bestanden zusätzlich Defender- und Integritätsprüfungen. Die vollständige Funktionsabdeckung (#556) und der breitere End-to-End-Test der Anordnungen (#553) bleiben offen.

## Downloads

**Stable / Latest: [Taxo 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9).** Vorheriger stabiler Stand: [10.24-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r3).

Windows 10/11 x64 · Windows 7 SP1 x64 · macOS Intel / Apple Silicon · [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.24-r9/Taxo_v10_24_candidate_r9_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.24-r9/SHA256SUMS_v10_24_r9.txt)

**Stable / Latest:** [Taxo 10.24-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.24-r9), 8 Dateien, exakte Quelle `e3770aa72b0744eee192979a2e569651bac4f257`. Die Schutzmechanismen für Fahrzeugdokumente und Backup/Restore gehören jetzt zur stabilen Version.


**Current Test:** [Taxo 10.25-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.25-r10), 8 Dateien, exakte Quelle `020d507ba40f565eb2e225d8dcb538188a3909a0`. r9 führte eine eigene TCC-Zuordnung Mitarbeiter↔Fahrzeug unabhängig vom Betriebsfahrer ein. r10 macht den Import staatlicher XLSX/Diia-Daten atomar: Mitarbeiterdaten, Militärprofil, Dokumente, unveränderter Rohdatensatz und Abgleich werden gemeinsam gespeichert, einschließlich der Neuanlage einer fehlenden Person; bei Fehlern wird alles zurückgerollt. Stable bleibt 10.24-r9.

Datenbanken und Dokumente in einem separaten Arbeitsordner speichern und vor Updates sichern. [Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Quick Start](../guides/QUICK_START.md)

Entwicklung: [START_HERE.md](../../START_HERE.md).

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
