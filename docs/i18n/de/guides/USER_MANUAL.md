# Taxo-Benutzerhandbuch

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 04.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r4**, exakte Produktquelle `2e08336a507d2599d666b3354870964e8a7f40df`, 8 Assets; START 1918/1918, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS. r4 ist ausschließlich Architektur: Dauerwert-Helfer wurden nach `src/taxo/duration_values.py` verschoben; Benutzerverhalten, DB/Schema, Plan/Fakt, Storage/Backup, Benutzerdaten und offizielle ukrainische Ausgabedokumente bleiben unverändert.
<!-- TAXO_RELEASE_STATE_END -->

Für Disponenten, Arbeitszeit-/Personalmitarbeiter, Fahrzeug-/Routenverantwortliche und Tachograph-Prüfer.

## Navigation
Hauptbereiche: Personal, Zeiterfassung, Pläne, Fahrzeuge, Routen, Dokumente, Tachograph, Berichte und Einstellungen. Betrieb umfasst außerdem Anordnungen, Korrespondenz, Unterweisungen, Praktika und STOIR.

## Personal
Mitarbeiter einmal anlegen; Rollen haben Gültigkeitszeiträume. Dokumente können unabhängig „erforderlich“ und „Frist überwachen“ sein. Gewählte Dateien werden in den verwalteten Workspace kopiert.

Unterstützte offizielle XLSX-Daten werden vor dem Anwenden angezeigt. Leere Registerfelder löschen lokale Daten nie automatisch; Identitätskonflikte erfordern Prüfung.

## Planung und Arbeitszeit
Plan und Ist sind getrennt. Monatsplanung, Detail-Schichten, Arbeitszeitmodelle und Abwesenheiten bereiten den Plan vor; bestätigte Ist-Daten werden nicht still überschrieben. Fahrer-Routenplanung bleibt getrennt.

## Fahrzeuge
Fahrzeugkarten enthalten Registrierung, Nutzung/Eigentum, Kilometer und Dokumente. Mehrere aktive Dokumente eines Typs sind möglich; Archivierung ist explizit. TCC-Zuordnung und operative Fahrerzuordnung sind getrennt.

## Betrieb
Routen enthalten genaue Zeitszenarien. Fahrtenblätter entstehen aus Plan/Routendaten und unterstützen Mehrtagestouren, Kilometerstände und Dokumentwarnungen. Anordnungen unterstützen explizite Mitarbeiter, Fahrzeuge/Paare und DOCX/PDF/JPG.

## Dokumente/Korrespondenz
Der Katalog verbindet quelleneigene Datensätze ohne Byte-Duplikate. **Auswahl öffnen** öffnet die Datei, **Zur Quelle** den Datensatz. Papierunterschrift und Scan sind getrennte Fakten.

Korrespondenz führt Eingang/Ausgang, Anhänge, tatsächlichen Versand/Empfang, Statushistorie, Fristen, Fälle und Verknüpfungen.

## Unterweisungen/STOIR/Tachograph
Dokumenterstellung bedeutet nicht Durchführung. STOIR verwaltet Wartung/Reparatur und echte Anhänge. Tachographerkennung ist nur ein Kandidat bis zur manuellen Bestätigung.

## Backup
Regelmäßig sichern und vor Rechnerwechsel eine vollständige Workspace-Kopie erzeugen. Restore zunächst in einer Test-/neuen Position prüfen.

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Gegenüber v10.27-r4 machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
