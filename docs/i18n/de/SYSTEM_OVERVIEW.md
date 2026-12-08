# Taxo — Systemübersicht

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 08.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r3**, unveränderliche exakte Quelle `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 Assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48076529394 / Lauf #153 SUCCESS. r3 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `monthly_shift_report_filename`, `_monthly_shift_print_cell` und `_split_month_days_a4` wurden aus `main.py` nach `src/taxo/monthly_shift_values.py` verschoben; `main.py` 15.120 → 15.057 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Historical Current Test v10.28-r9 — Fahrzeugdokumentbericht bei kleinem Viewport

Im Bericht **„Status der Fahrzeugdokumente“** stehen Datum, zwei Filter, Zusammenfassung und Aktionen jetzt in getrennten Zeilen, sodass die bestätigten Bedienelemente im deterministischen Tk-Stress-Viewport 900×540 erreichbar bleiben. Berichtsdaten, Fristregeln, PDF/XLSX-Inhalt, Dateinamen-Helfer und Storage ändern sich nicht; #556 bleibt für physische DPI- und breitere manuelle UI-Abnahme offen.


## Historical Current Test 10.28-r6 — einheitliches Speichern von Berichten

Für P-5, **Status der Fahrzeugdokumente** und Arbeitszeitberichte wird zuerst **PDF — zum Drucken** oder **Excel — zur Bearbeitung** gewählt und danach nur **Speichern…** verwendet. In P-5 öffnet **Letzte Datei öffnen** die zuletzt erzeugte Datei des gewählten Formats. Die Speicherdialoge verwenden einheitlich „Kontrolle №340“. Berichtsinhalte und Berechnungen bleiben unverändert.

Taxo ist ein Desktop-Informationssystem für Verkehrsunternehmen. Es verbindet Personal, Fahrzeuge, Dienstpläne, Arbeitszeit, Fahrtenblätter, Anordnungen, Korrespondenz, Unterweisungen, Dokumente, Wartung, Tachographen, Berichte und Sicherungen in einem Arbeitsbereich.

## Hauptmodule
1. **Personal** — Mitarbeiterkarten, Rollen mit Gültigkeitszeiträumen, Dokumente, Fristenkontrolle, Pläne, Zeiterfassung und Berichte.
2. **Fahrer und Arbeitszeit** — Plan/Ist, geteilte Schichten, Lenk-/Arbeits-/Ruhezeit, 60-Tage-Register und Tätigkeitsbescheinigungen.
3. **Fahrzeuge** — Fahrzeugkarten, Kilometerstände, Dokumente, verwaltete Kopien, lokale Dokumentkontrolle und TCC-Zuordnungen.
4. **Betrieb** — Routen, Fahrtenblätter, eindeutige Fahrer–Fahrzeug-Paare, Anordnungen, Beteiligte und Fahrzeuge.
5. **Dokumente** — eigene Vorlagen, vorbereitete DOCX/PDF, Revisionen, Papierunterschrift, optionale Scans, logische Ordner und ein einheitlicher read-only Katalog quelleneigener Dateien.
6. **Korrespondenz** — Eingang/Ausgang, Nummerierung, Anhänge, tatsächliche Versand-/Empfangsfakten, Fristen, Fälle und Verknüpfungen.
7. **Unterweisungen und Praktika** — Standardprogramme, Planung, Mitarbeiterlisten, vorbereitete Dokumente und getrennte Nachweise der Durchführung.
8. **STOIR** — Wartungs-/Reparaturereignisse, Anträge, Kilometerbezug und verwaltete Ereignis-/Antragsdateien.
9. **Tachograph** — analoge Schaublätter, Erkennungskandidaten, manuelle Bestätigung und Berichte.
10. **Sicherung** — leichte Sicherung sowie vollständige Workspace-Migration/Wiederherstellung.

## Speicherung
Programmdateien und Arbeitsdaten sind getrennt. Der ausgewählte Workspace enthält SQLite-Datenbanken, verwaltete Dokumentkopien, Scans, Output, Sicherungen, Archive und Logs.

## Lokalisierung
10.27-r3 führt eine reine Anzeige-Lokalisierung für uk/en/de/es/fr/ko/ja/zh-CN ein. Ukrainisch bleibt kanonisch für gespeicherte Geschäftswerte. Offizielle ukrainische Ausgangsformulare werden nicht stillschweigend übersetzt.

## Sicherheitsgrenze
Taxo unterstützt Erfassung und Dokumentvorbereitung; automatische Vorschläge und Erkennung müssen von einem Menschen geprüft werden. Registerdaten, lokale operative Daten und gespeicherte Dateikopien bleiben getrennte Datenquellen.

## Stable 10.28-r3 — Architekturgrenze
Routenplan-/Zeit-Helper gehören jetzt zu `src/taxo/route_schedule.py`; der historische Zugriff über `main.<name>` bleibt durch Import/Re-Export erhalten. Die vorgeschlagenen DOCX/PDF-Dateinamen aus r1/r2 sind lesbar und zeigen keine internen IDs. DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten und offizielle ukrainische Ausgaben bleiben unverändert.


## Historical Test 10.28-r4 — Architekturgrenze
Dauerwert-Konvertierungen gehören jetzt zu `src/taxo/duration_values.py`; historischer `main.<name>`-Zugriff bleibt erhalten. `main.py` hat 15.414 Zeilen. UI/Geschäftsverhalten und Daten-/Storage-Verträge sind unverändert.
