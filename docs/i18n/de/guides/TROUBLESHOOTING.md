# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo startet nicht:** vollständiges Paket entpacken/installieren; START.bat nicht aus ZIP starten.

**Workspace nicht verfügbar:** Pfad, Schreibrechte und Workspace-Lock prüfen. Bei synchronisierten Ordnern Synchronisierung abwarten und Parallelbetrieb vermeiden.

**Dokumentkopie fehlt:** Ein Datenbankpfad beweist keine vorhandenen Bytes. Verwalteten Ordner und Vollbackup prüfen; ohne Quelle/Backup kann die Originaldatei nicht rekonstruiert werden.

**Bericht ohne Ist:** Plan und Ist sind getrennt; Ist erfassen/bestätigen oder eine ausdrücklich erlaubte Planübernahme wählen.

**Sprache ändert sich nicht:** 10.27-r3 wendet die gespeicherte Sprache nach Neustart an.

**Falsche Installer-Sprache:** Installer neu starten und eine der acht Sprachen wählen. Die Programmsprache wird separat in Taxo gewählt.

Nach Update: Start, Workspace, Mitarbeiterrolle, Fahrzeugdokument, Zeittag, Katalog-Navigation und Backup/Restore prüfen.

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r8_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
