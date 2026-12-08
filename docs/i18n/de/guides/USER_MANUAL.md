# Taxo-Benutzerhandbuch

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 08.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r5**, unveränderliche exakte Quelle `f56c4dce5976874676e739f78ab06ea792509819`, 8 Assets, prerelease=true; START **1983/1983 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48155254833 / Lauf #155 SUCCESS. r5 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `parse_hours`, `duration_minutes`, `segment_duration` und `_interval_overlap_minutes` wurden aus `main.py` nach `src/taxo/clock_durations.py` verschoben; `main.py` 15.041 → 15.018 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
