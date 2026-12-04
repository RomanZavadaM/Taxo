# Betrieb und STOIR

> **Current Test 10.28-r4:** reiner Architektur-Schritt Issue #290 — Dauerwert-Konvertierungen wurden nach `src/taxo/duration_values.py` verschoben; Benutzerverhalten, DB/Schema, Plan/Fakt und Storage bleiben unverändert. Stable/Latest bleibt **10.28-r3**.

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
