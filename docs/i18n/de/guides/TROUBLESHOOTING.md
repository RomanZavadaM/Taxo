# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 Assets; exact-source START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #47823128673 SUCCESS. r1 behebt die in 10.28-r6/r7 eingeführte Navigationsregression: die direkten Hauptpunkte **Zeiterfassung**, **Dienstpläne** und **Berichte** sind wieder vorhanden. **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg erhalten. Regressionstests verlangen jetzt ausdrücklich die Hauptzugänge. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für den breiteren UX-/manuellen Abnahmerahmen OPEN.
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
