# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r10**, exakte Produktquelle `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 Assets; START 1944/1944, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47789161383 SUCCESS. r10 ist ein begrenzter Architektur-Schritt für Issue #290: `_merge_dt_intervals` und `_subtract_dt_intervals` wurden aus `main.py` nach `src/taxo/datetime_intervals.py` verschoben; `main.py` 15.172 → 15.141 Zeilen. UI, DB/Schema, Plan/Ist, Attestierungsregeln, Storage/Backup, offizielle Formulare und Nutzerverhalten bleiben unverändert. Issue #290 bleibt OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo startet nicht:** vollständiges Paket entpacken/installieren; START.bat nicht aus ZIP starten.

**Workspace nicht verfügbar:** Pfad, Schreibrechte und Workspace-Lock prüfen. Bei synchronisierten Ordnern Synchronisierung abwarten und Parallelbetrieb vermeiden.

**Dokumentkopie fehlt:** Ein Datenbankpfad beweist keine vorhandenen Bytes. Verwalteten Ordner und Vollbackup prüfen; ohne Quelle/Backup kann die Originaldatei nicht rekonstruiert werden.

**Bericht ohne Ist:** Plan und Ist sind getrennt; Ist erfassen/bestätigen oder eine ausdrücklich erlaubte Planübernahme wählen.

**Sprache ändert sich nicht:** 10.27-r3 wendet die gespeicherte Sprache nach Neustart an.

**Falsche Installer-Sprache:** Installer neu starten und eine der acht Sprachen wählen. Die Programmsprache wird separat in Taxo gewählt.

Nach Update: Start, Workspace, Mitarbeiterrolle, Fahrzeugdokument, Zeittag, Katalog-Navigation und Backup/Restore prüfen.

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Gegenüber v10.27-r4 machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
