# Taxo — Produktstatus

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** **Stable/Latest = v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit denselben 8 kanonischen Assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/Integrität PASS. Test-Publisher #47823128673 und Stable-Promotion-Publisher #47826029577 waren erfolgreich; Promotion verwendete denselben Tag, dieselbe Quelle und dieselben Assets ohne Neubau oder Tag-Verschiebung. Vorheriger Stable / Rollback: **v10.28-r3**. r1 stellt direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** wieder her und behält **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** als zusätzlichen Weg. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für breitere/manuelle UX-Abnahme OPEN.

> **Stable-Assets:** nach der Release-Wartung verwenden die veröffentlichten 10.29-r1-Dateien saubere Namen ohne `candidate`; Version/Tag/exakte Produktquelle sind unverändert, die 7 ZIP/EXE-Assets wurden nicht neu gebaut und behielten ID/SHA-256, das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — Architektur der Arbeitssegmente
- 12 reine Normalisierungs-/Integritätshelfer wurden aus `main.py` nach `src/taxo/worklog_segments.py` verschoben.
- Alte `main.<name>` / `core.<name>` Zugriffe bleiben durch Import/Re-Export erhalten.
- `main.py`: 15.414 → 15.172 Zeilen.
- Keine Änderung an UI, DB/Schema, Plan/Ist, Storage/Backup, Nutzerdaten oder offiziellen Formularen.
- Issue #290 bleibt OPEN.

## 10.28-r5 — Berichts-UX und Begriffe
- P-5: ein Formatwähler + einmal **Speichern…** + einmal **Letzte Datei öffnen**.
- Fahrzeugdokumentstatus: Formatwähler + einmal **Speichern…**.
- Ausgewählter Mitarbeiter und Legacy-Arbeitszeitberichte: Formatwähler + einmal **Speichern…**.
- Kontrolle №340 ist in den Speicherdialogen einheitlich benannt.
- Inhalte/Berechnungen, DB/Schema, Plan/Ist, Storage/Backup, Dateinamen-Helfer und Navigationsrouten bleiben unverändert.
- Stable/Latest bleibt v10.28-r3; r5 ist Current Test.

**Stable / Latest:** **10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 unveränderte Assets, prerelease=false, GitHub Latest; Stable-Promotion #47826029577 SUCCESS. **Vorheriger Stable / Rollback:** 10.28-r3.

## 10.28-r4 — Architektur der Dauerwerte
- Sieben Hilfsfunktionen für Dauerwerte wurden aus `main.py` nach `src/taxo/duration_values.py` verschoben.
- Historischer Zugriff über `main.<name>` bleibt per Import/Re-Export erhalten.
- `main.py`: 15.473 → **15.414** Zeilen.
- Kein Wechsel bei UI/Geschäftslogik, DB/Schema, Plan/Fakt, Storage/Backup, Benutzerdaten oder offiziellen ukrainischen Ausgaben.
- Stable/Latest bleibt v10.28-r3; r4 ist der vorherige Test, r5 ist Current Test.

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
