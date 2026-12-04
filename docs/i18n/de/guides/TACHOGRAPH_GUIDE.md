# Tachograph

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 04.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r4**, exakte Produktquelle `2e08336a507d2599d666b3354870964e8a7f40df`, 8 Assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS. r4 ist ausschließlich Architektur: Dauerwert-Helfer wurden nach `src/taxo/duration_values.py` verschoben; Benutzerverhalten, DB/Schema, Plan/Fakt, Storage/Backup, Benutzerdaten und offizielle ukrainische Ausgabedokumente bleiben unverändert.
<!-- TAXO_RELEASE_STATE_END -->

Taxo unterstützt Scans analoger Tachograph-Schaublätter als eigene Quellendomäne.

Ablauf: Fahrer/Fahrzeug/Datum wählen → Scan hinzufügen/öffnen → Erkennung nur als Kandidat verwenden → Intervalle prüfen/bearbeiten → bestätigte Intervalle speichern → Berichte/Statistik verwenden.

Der Scan liegt im Tachograph-Speicher und besitzt eine stabile Datensatz-ID. Der Dokumentkatalog zeigt ihn read-only und kann zum exakten Tachographdatensatz navigieren.

Automatische Erkennung ist kein bestätigter Fakt; verantwortliche Nutzer müssen vor Nutzung in der Arbeitszeitanalyse prüfen.

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Gegenüber v10.27-r4 machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
