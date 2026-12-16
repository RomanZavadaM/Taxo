# Taxo-Benutzerhandbuch

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Wählen Sie im Fahrzeugdokumentenbericht PDF oder Excel und speichern Sie den Bericht. „Letzten öffnen“ öffnet die zuletzt in diesem Fenster gespeicherte Datei. Ein Formatwechsel oder ein abgebrochener Speichervorgang ändert die Auswahl nicht.

Scrollen Sie in der Vorschau der Anordnung. Erstellen, Drucken und Schließen bleiben erreichbar. Bearbeiten ist nur bei freigegebenen Änderungen möglich.

Bei geänderten Routen, Wartungs- und Reparaturformularen sowie Fahrtenschreiberintervallen erscheint beim Schließen oder Abbrechen eine Rückfrage. Mit Nein bearbeiten Sie weiter, mit Ja verwerfen Sie die Änderungen.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.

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
