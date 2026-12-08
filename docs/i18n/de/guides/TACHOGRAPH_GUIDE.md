# Tachograph

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 08.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r5**, unveränderliche exakte Quelle `f56c4dce5976874676e739f78ab06ea792509819`, 8 Assets, prerelease=true; START **1983/1983 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48155254833 / Lauf #155 SUCCESS. r5 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `parse_hours`, `duration_minutes`, `segment_duration` und `_interval_overlap_minutes` wurden aus `main.py` nach `src/taxo/clock_durations.py` verschoben; `main.py` 15.041 → 15.018 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Taxo unterstützt Scans analoger Tachograph-Schaublätter als eigene Quellendomäne.

Ablauf: Fahrer/Fahrzeug/Datum wählen → Scan hinzufügen/öffnen → Erkennung nur als Kandidat verwenden → Intervalle prüfen/bearbeiten → bestätigte Intervalle speichern → Berichte/Statistik verwenden.

Der Scan liegt im Tachograph-Speicher und besitzt eine stabile Datensatz-ID. Der Dokumentkatalog zeigt ihn read-only und kann zum exakten Tachographdatensatz navigieren.

Automatische Erkennung ist kein bestätigter Fakt; verantwortliche Nutzer müssen vor Nutzung in der Arbeitszeitanalyse prüfen.

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
