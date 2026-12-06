# Betrieb und STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 06.12.2026:** Stable/Latest **v10.28-r3**; Current Test **v10.28-r9**, Quelle `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 Assets; START 1938/1938 + Plattform/Security PASS; Publisher #47690626094 SUCCESS. r9: Issue #290, 12 pure Helper → `src/taxo/worklog_segments.py`; `main.py` 15.414 → 15.172. Keine UI/DB/Storage/Formular/Nutzeränderung; #290 OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Betrieb
Der Arbeitsbereich umfasst Routen, Fahrer–Fahrzeug-Paare, Fahrtenblätter, Anordnungen und vorbereitete Dokumente.

Anordnungen können mehrere Mitarbeiter/Fahrzeuge und explizite Paare enthalten. Beteiligte bleiben editierbar; der Papierprozess ist dort maßgeblich, wo das Unternehmen ihn so definiert.

## Fahrtenblätter
Ausgabedokumente aus Plan/Routendaten, mit Kalender/Datumsnavigation, Mehrtagestouren, geplanten/tatsächlichen Kilometerständen, Zuordnungen und Dokumentwarnungen.

## STOIR
Wartung/Reparatur speichert Ereignisse, Datum, Kilometer usw. Reparaturanträge sind getrennte Datensätze. Echte Dateien zu Ereignis/Antrag werden in `Data/STOIRDocuments` verwaltet und mit exaktem Fahrzeug/Ereignis/Antrag verknüpft.

Originale werden beim Erstellen einer verwalteten Kopie nicht verschoben/gelöscht. Größe/Hash und Workspace-Grenzen werden geprüft; Vollbackup umfasst Dateien und Metadaten.

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Gegenüber v10.27-r4 machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
