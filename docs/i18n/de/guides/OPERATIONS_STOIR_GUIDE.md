# Betrieb und STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 06.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r8**, exakte Produktquelle `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 Assets; START 1931/1931, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47681414488 SUCCESS. r8 behebt ein bestätigtes Abschneiden von Bedienelementen im Bericht **„Status der Fahrzeugdokumente“** bei kleinem Viewport, indem Datum, Filter, Zusammenfassung und Aktionen in getrennte Zeilen gelegt werden. Berichtsdaten, PDF/XLSX-Inhalt, DB/Schema, Plan/Ist, Dateinamen-Helfer und Storage/Backup bleiben unverändert. Issue #556 bleibt für physische/manuelle DPI- und breitere UI-Abnahme OPEN.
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
