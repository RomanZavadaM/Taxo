# Tachograph

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 Assets, prerelease=true; START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48566023401 / Lauf #158 SUCCESS. r8 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `schedule_audit_day_status_text` wurde aus `main.py` nach `src/taxo/schedule_audit_values.py` verschoben; `main.py` 14.968 → 14.957 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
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
