# Taxo — Produktstatus

## 10.28-r4 — Dauerwert-Architektur
- sieben Dauer-Konvertierungen liegen nun in `src/taxo/duration_values.py`;
- `main.py`: 15.473 → **15.414** Zeilen;
- alte `main.<name>`-Zugriffe bleiben verfügbar;
- UI/Geschäftslogik, DB/Schema, Plan/Fakt, Storage/Backup und offizielle ukrainische Ausgaben bleiben unverändert;
- Stable/Latest bleibt 10.28-r3.

**Stable / Latest:** 10.28-r3. **Current Test:** 10.28-r4, exakte Quelle `2e08336a507d2599d666b3354870964e8a7f40df`, 8 Assets, prerelease=true; START 1918/1918 + Plattform-/Security-Prüfungen PASS; Publisher #47425411982 SUCCESS.

## 10.28-r3 — Routenplan-Architektur
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` und `route_schedule_to_text` wurden gemeinsam nach `src/taxo/route_schedule.py` verschoben;
- bisheriger Zugriff über `main.<name>` bleibt per Import/Re-Export erhalten;
- `main.py`: 15.580 → 15.473 Zeilen; No-Growth-Grenze 15.473;
- das neue Modul hat keine Tk-Abhängigkeit und importiert `main` nicht;
- UI/Geschäftsverhalten, DB/Schema, Plan/Ist, Storage/Backup, Benutzerdaten und offizielle ukrainische Ausgaben bleiben unverändert;
- Issue #290 bleibt für die breitere Modularisierung offen.

## 10.28-r2 — Dateiname des vorbereiteten PDF
- keine interne Dokument-ID im vorgeschlagenen Dateinamen;
- Format: `<Titel>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`;
- ungültiger/alter Zeitstempel: `дата-невідома`;
- PDF-Inhalt, Provenienz, Katalog/Speicher/Index, DB/Schema und Plan/Ist bleiben unverändert.
- Issue #164 bleibt für die breitere Dateinamen-UX offen.

## 10.28-r2 — Dateiname des vorbereiteten DOCX
- interne `snapshot_id` erscheint nicht mehr im vorgeschlagenen Dateinamen;
- Format: `<Titel>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`;
- alte/ungültige Zeitwerte: `дата-невідома`;
- Exportansichten verwenden geprüfte `created_at + edit_revision`;
- Snapshot/Provenienz, Store/Index/Katalog, DB/Schema und DOCX-Inhalt bleiben unverändert;
- Issue #164 bleibt offen.
## 10.27-r10 — Dateiname der bearbeitbaren DOCX-Kopie
- `_edit` und `Taxo_document_edit.docx` werden nicht mehr angezeigt;
- bekannte Quelle: `<Name>_копія-для-редагування.docx`;
- Fallback: `Підготовлений_документ_копія-для-редагування.docx`;
- DOCX-Inhalt, Snapshot, Katalog/Speicher, DB/Schema und Plan/Ist bleiben unverändert;
- Issue #164 bleibt offen.

## 10.27-r9 — Dateinamen-Fallback des einfachen Monatsplans
- Bei einem einzelnen Mitarbeiter ohne Namen wird `ID-...` nicht mehr vorgeschlagen.
- Mit Personalnummer: `працівник-<Personalnummer>`.
- Ohne Name und Personalnummer: `працівник-<Taxo-ID>`.
- Benannte Mitarbeiter, Mehrfachauswahl, Plandaten, PDF/XLSX-Inhalte, DB/Schema, Plan/Ist und Speicher/Backup bleiben unverändert.
- Issue #164 bleibt für die breitere UX-/Berichtsnamenslinie offen.

## 10.27-r8 — Dateiname für Kontrolle №340
- vorgeschlagener PDF-Dateiname: `Контроль_340_YYYY-MM_<Name>.pdf`;
- der frühere Name `Аналіз_340_<Name>_YYYY_MM.pdf` wird nicht mehr vorgeschlagen;
- Berechnungen, PDF-Inhalt, Fahrer-/Monatsauswahl, DB/Schema, Plan/Ist, Storage/Backup bleiben unverändert;
- Issue #164 bleibt für die breitere UX-/Berichtsnamen-Linie offen.

## 10.27-r7 — Dateiname des Fahrzeugdokument-Statusberichts
- der Dateiname enthält Berichtsdatum, Fahrzeugbereich und Statusbereich;
- alle vier Kombinationen aus aktiv/alle × Probleme/alle erhalten unterschiedliche lesbare PDF/XLSX-Namen;
- Berichtsinhalte/Filter, DB/Schema/Business/Storage/Backup bleiben unverändert;
- Issue #164 bleibt für die breitere UX-/Berichtsnamen-Linie offen.

## 10.27-r6 — Teilnehmer-UI in schmalen Fenstern
- Auswahlhinweis und Bearbeitungs-Identität passen den Textumbruch an die tatsächliche Breite an;
- Live-Tk-Regression prüft Picker 760×520 und Bearbeitungsdialog 520×240;
- Hauptaktionen bleiben sichtbar und innerhalb der Dialoggrenzen;
- DB/Schema/Business/Storage und offizielle ukrainische Ausgaben bleiben unverändert;
- Issue #556 bleibt für die breitere manuelle DPI-/Navigationsabnahme offen.

## 10.27-r5 — P-5-Dateiname nach Personengruppe
- nur aktive: `Табель_П5_YYYY-MM_активні-працівники.*`;
- alle Beschäftigten: `Табель_П5_YYYY-MM_усі-працівники.*`;
- nur der vorgeschlagene Dateiname ändert sich; P-5-Inhalt, Plan/Ist, DB/Storage/Backup bleiben unverändert;
- Issue #164 bleibt für die breitere UX-Linie offen.

## 10.27-r4 — Schutz beim Bearbeiten von Teilnehmern
- vor dem Speichern von Rolle/Notiz wird die aktive Anordnung erneut geprüft;
- ein veralteter Bearbeitungsdialog kann nach einem Wechsel im Register nicht in die vorherige Anordnung schreiben;
- die vorhandene Abdeckung für Hinzufügen/Suche/Bearbeiten/Entfernen/erneutes Öffnen/Preview/DOCX/PDF/JPG/Backup→Restore bleibt;
- keine Änderung an DB/Schema, Plan/Ist, Storage oder eingefrorenem Teilnehmer-Snapshot;
- Issue #553 ist nach ausdrücklicher Abnahme durch den Eigentümer als completed geschlossen.

## Funktionsstand
Taxo umfasst Personal/Fahrer, Arbeitszeitplanung und Ist-Daten, Routen/Fahrtenblätter, Anordnungen, Korrespondenz, Unterweisungen/Praktika, Fahrzeuge/Dokumentkontrolle, STOIR, analoge Tachographen, Berichte, Dokumentablage und Workspace-Sicherung/Wiederherstellung.

Der einheitliche Dokumentkatalog zeigt vorhandene quelleneigene Dateien, ohne eine zweite physische Dokumentdatenbank zu erzeugen. OCR/KI folgt ANALYZE → PROPOSE → REVIEW → ausdrücklichem APPLY.

## Lokalisierung
Runtime-UI und Windows/Windows-7-Installer unterstützen uk/en/de/es/fr/ko/ja/zh-CN. Die Lokalisierung ist nur Anzeige: gespeicherte kanonische Geschäftswerte, beliebige Benutzerdaten und offizielle ukrainische Ausgabedokumente werden nicht stillschweigend umgeschrieben oder übersetzt.
