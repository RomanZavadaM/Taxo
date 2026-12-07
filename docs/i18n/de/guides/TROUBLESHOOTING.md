# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** **Stable/Latest = v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit denselben 8 kanonischen Assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/Integrität PASS. Test-Publisher #47823128673 und Stable-Promotion-Publisher #47826029577 waren erfolgreich; Promotion verwendete denselben Tag, dieselbe Quelle und dieselben Assets ohne Neubau oder Tag-Verschiebung. Vorheriger Stable / Rollback: **v10.28-r3**. r1 stellt direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** wieder her und behält **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** als zusätzlichen Weg. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für breitere/manuelle UX-Abnahme OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo startet nicht:** vollständiges Paket entpacken/installieren; START.bat nicht aus ZIP starten.

**Workspace nicht verfügbar:** Pfad, Schreibrechte und Workspace-Lock prüfen. Bei synchronisierten Ordnern Synchronisierung abwarten und Parallelbetrieb vermeiden.

**Dokumentkopie fehlt:** Ein Datenbankpfad beweist keine vorhandenen Bytes. Verwalteten Ordner und Vollbackup prüfen; ohne Quelle/Backup kann die Originaldatei nicht rekonstruiert werden.

**Bericht ohne Ist:** Plan und Ist sind getrennt; Ist erfassen/bestätigen oder eine ausdrücklich erlaubte Planübernahme wählen.

**Sprache ändert sich nicht:** 10.27-r3 wendet die gespeicherte Sprache nach Neustart an.

**Falsche Installer-Sprache:** Installer neu starten und eine der acht Sprachen wählen. Die Programmsprache wird separat in Taxo gewählt.

Nach Update: Start, Workspace, Mitarbeiterrolle, Fahrzeugdokument, Zeittag, Katalog-Navigation und Backup/Restore prüfen.

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
