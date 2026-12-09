# Taxo — Administration

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 09.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r6**, unveränderliche exakte Quelle `637356e7c5df694d68f4119e2231e696a8887308`, 8 Assets, prerelease=true; START **1990/1990 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48389929945 / Lauf #156 SUCCESS. r6 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `format_hours`, `_month_export_items` und `_default_export_day_type` wurden aus `main.py` nach `src/taxo/report_export_values.py` verschoben; `main.py` 15.018 → 15.004 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Workspace
Der Workspace enthält alle veränderlichen Daten und bleibt getrennt von Programmdateien. Lokal, SMB/NAS oder synchronisiert ist möglich; gemäß Workspace-Lock darf nur eine Taxo-Instanz gleichzeitig Eigentümer sein.

Bei Cloud-Synchronisierung niemals parallel auf zwei Rechnern arbeiten.

## Sicherungen
Regelmäßige leichte Sicherungen und periodische Vollkopien. Vor Update, Massenimport oder größeren Korrekturen sichern. Restore prüft Datenbanken und verwaltete Dateien.

## Updates
Programmbinaries aktualisieren, ohne den Workspace zu ersetzen. Danach Start, Workspace, Personal, Fahrzeugdokumente, Zeiterfassung, Katalog und Backup prüfen.

## Sprachen
10.27-r3 speichert die UI-Locale als Einstellung. Eine Sprachänderung migriert oder übersetzt die Datenbank nicht.

## Sicherheit
Nur offizielle GitHub-Assets nutzen und SHA-256 prüfen. Windows/Win7-Pakete durchlaufen Malware- und Integrity-Gates. Neue Abhängigkeiten müssen die Lizenzpolitik erfüllen; PyMuPDF/fitz ist verboten.

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
