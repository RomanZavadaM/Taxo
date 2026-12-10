# Berichte und Drucken

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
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

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Die Stable-Asset-Dateinamen auf GitHub verwenden das saubere Format `Taxo_v10_29_r8_...`, die veröffentlichten **Portable-ZIPs** erzeugen nach dem Entpacken jedoch weiterhin einen obersten Ordner mit `candidate_r8` im Namen. Dies ist ein bekanntes Verpackungsproblem von 10.29-r8, das beim finalen Release-Readiness-Audit gefunden wurde; `Taxo.exe` / `Taxo.app` melden weiterhin Version 10.29-r8.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
