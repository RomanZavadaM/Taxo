# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

## Aktueller Stand

**Stable / Latest:** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 kanonische Dateien, exakte Produktquelle `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test:** [Taxo 10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), prerelease=true, 8 kanonische Dateien, exaktes unveränderliches Produkt-/Tag-Ziel `f1ff1428b350f4b6d6879f94c94cfe1375531f63`. Die finalen Exact-Source-Prüfungen für Windows, Windows 7 und macOS Intel/ARM sowie Defender/Integrität für Windows/Win7 waren erfolgreich; Publisher #46443441180 war erfolgreich.

**Stable / Latest bleibt v10.26-r4.** r6 dient zur Prüfung des gemeinsamen Dokumentenkatalogs und der exakten Navigation zum Quelldatensatz; die Stable-Download-Links bleiben absichtlich bei r4.

## Neu in r6

Der gemeinsame Dokumentenkatalog indiziert nun schreibgeschützt drei bestehende Quellen, ohne Dateien zu verschieben oder zu duplizieren:

- Korrespondenz und geprüfte verwaltete Anhänge;
- Mitarbeiterdokumente aus `employee_documents`;
- Fahrzeugdokumente aus `vehicle_documents`.

Die Quellmodule bleiben Eigentümer von Dateien und Metadaten. Verknüpfungen verwenden stabile Taxo-IDs statt Namensvergleiche. r6 ergänzt die separate Aktion **„Zur Quelle“**: Korrespondenz öffnet den exakten Brief, ein Mitarbeiterdokument den exakten Registereintrag (bei Bedarf auch archiviert) und ein Fahrzeugdokument das exakte Fahrzeug samt Dokumenteintrag. Verwaltete Fahrzeugkopien werden anhand von Größe/SHA256 geprüft, Korrespondenz-Anhänge verwenden ihre vorhandene Integritätsprüfung und „Meine Ordner“ speichern nur logische Zuordnungen. r6 aktiviert weder OCR/AI APPLY noch automatisches Zusammenführen von Duplikaten oder physisches Umsortieren von Dateien.

Stable r4 enthält weiterhin das flexible TCC-Modell: eine Person kann mehreren Fahrzeugen zugeordnet sein; ein Fahrzeug kann 0, 1 oder mehrere TCC-Personen haben; Fahrzeuge ohne Person bleiben in der Meldung und werden mit leerem Personenfeld exportiert.

## Sprachstatus

Die **Benutzeroberfläche von Taxo ist derzeit Ukrainisch**. Es gibt keinen Laufzeit-Sprachumschalter für die UI. Der Windows-Installer unterstützt Ukrainisch und Englisch. Diese Seite ist eine deutsche Übersetzung der Dokumentation/README, nicht eine deutsche Programmoberfläche.

## Download — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Vollständiger Release](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).
