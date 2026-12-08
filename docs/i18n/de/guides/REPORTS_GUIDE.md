# Berichte und Drucken

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 08.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r3**, unveränderliche exakte Quelle `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 Assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48076529394 / Lauf #153 SUCCESS. r3 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `monthly_shift_report_filename`, `_monthly_shift_print_cell` und `_split_month_days_a4` wurden aus `main.py` nach `src/taxo/monthly_shift_values.py` verschoben; `main.py` 15.120 → 15.057 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Im Bericht **„Status der Fahrzeugdokumente“** stehen Datum, zwei Filter, Zusammenfassung und Aktionen jetzt in getrennten Zeilen, sodass die bestätigten Bedienelemente im deterministischen Tk-Stress-Viewport 900×540 erreichbar bleiben. Berichtsdaten, Fristregeln, PDF/XLSX-Inhalt, Dateinamen-Helfer und Storage ändern sich nicht; #556 bleibt für physische DPI- und breitere manuelle UI-Abnahme offen.


## 10.28-r5 — einheitliches Speichern von Berichten

Für P-5, **Status der Fahrzeugdokumente** und Arbeitszeitberichte wird zuerst **PDF — zum Drucken** oder **Excel — zur Bearbeitung** gewählt und danach nur **Speichern…** verwendet. In P-5 öffnet **Letzte Datei öffnen** die zuletzt erzeugte Datei des gewählten Formats. Die Speicherdialoge verwenden einheitlich „Kontrolle №340“. Berichtsinhalte und Berechnungen bleiben unverändert.

Taxo erstellt PDF und/oder Excel für Zeiterfassung, Dienstpläne, Personal, Fahrer-Arbeits-/Ruhezeit, 60-Tage-Register, Fahrtenblätter, Tätigkeitsbescheinigungen, Fahrzeugdokumentstatus und operative Nachweise.

- Fehlende Fakten werden nicht erfunden.
- PDF ist druckorientiert; Excel dient kontrollierter Bearbeitung/Analyse.
- Bericht vor offizieller Nutzung prüfen.
- Papierunterschrift und Scan sind getrennt.
- Generated Output wird nicht automatisch Quelldokument im Katalog.

Bei Mitarbeiterplänen Personen ausdrücklich auswählen. Fahrzeugdokumentberichte sind stichtagsbezogen; lokale Kontrolle ist von Registerabgleich getrennt.

PDF/Bilder können intern angesehen werden; DOCX wird bei Bedarf extern geöffnet. Fehlende Ausgabedateien aus dem besitzenden Datensatz neu erzeugen.

## Dateinamen des Fahrzeugdokumentberichts — 10.27-r7
Der vorgeschlagene PDF/XLSX-Dateiname enthält jetzt Berichtsdatum, Fahrzeugumfang (`in Betrieb` oder `alle Fahrzeuge`) und Statusumfang (`Probleme/Warnungen` oder `alle Status`). Inhalt und Filter des Berichts bleiben unverändert; nur Kollisionen verschiedener Filterkombinationen beim Speichern werden vermieden.

## PDF-Dateiname für Kontrolle №340 — 10.27-r8
Für **Kontrolle №340 / Bilanz eines Fahrers** lautet der vorgeschlagene PDF-Dateiname jetzt `Контроль_340_YYYY-MM_<Name>.pdf` statt `Аналіз_340_<Name>_YYYY_MM.pdf`. Berechnungen, PDF-Inhalt und Berichtsdaten bleiben unverändert; geändert wird nur der vorgeschlagene Dateiname.


## Dateinamen-Fallback des einfachen Monatsplans — 10.27-r9
Bei einem einzelnen Mitarbeiter ohne Namen schlägt Taxo im PDF/XLSX-Dateinamen nicht mehr `ID-...` vor. Mit Personalnummer wird `працівник-<Personalnummer>`, sonst `працівник-<Taxo-ID>` verwendet. Dateinamen für benannte Mitarbeiter und Mehrfachauswahlen sowie Daten und Dokumentinhalt bleiben unverändert.

## Dateiname der bearbeitbaren DOCX-Kopie — 10.27-r10
Taxo schlägt `<Originalname>_копія-для-редагування.docx` vor; ohne Quellpfad `Підготовлений_документ_копія-для-редагування.docx`. Dokument, Snapshot, Registrierung, Katalog und Speicher bleiben unverändert.

## Dateiname des vorbereiteten DOCX — 10.28-r1
Der vorgeschlagene DOCX-Dateiname ist jetzt `<Titel>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` und zeigt die interne Snapshot-ID nicht mehr an. Alte/ungültige Zeitwerte verwenden `дата-невідома`. Snapshot, Provenienz, Registrierung, Speicher und DOCX-Inhalt bleiben unverändert.

## Routenplan-Architektur — 10.28-r3
10.28-r3 ändert weder Berichtsinhalte noch Druckregeln. Routenpunkt-Parser/Serializer und gemeinsame Zeit-Helper wurden zusammen aus `main.py` nach `src/taxo/route_schedule.py` verschoben, ohne `time_to_minutes` zu duplizieren. Der bisherige `main.<name>`-API-Zugriff bleibt erhalten. Werte im Fahrtenblatt, Mitternachtswechsel, DB/Schema, Plan/Ist, Storage und offizielle ukrainische Formulare bleiben unverändert.

## Dateiname des vorbereiteten PDF — 10.28-r2
Für eine kontrollierte PDF-Kopie schlägt Taxo `<Titel>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf` vor; bei nicht lesbaren alten Zeitstempeln wird `дата-невідома` verwendet. Die interne Dokument-ID wird nicht mehr angezeigt. PDF-Inhalt und Provenienz bleiben unverändert.

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
