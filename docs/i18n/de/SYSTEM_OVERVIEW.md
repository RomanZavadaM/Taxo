# Taxo — Systemübersicht

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Wählen Sie im Fahrzeugdokumentenbericht PDF oder Excel und speichern Sie den Bericht. „Letzten öffnen“ öffnet die zuletzt in diesem Fenster gespeicherte Datei. Ein Formatwechsel oder ein abgebrochener Speichervorgang ändert die Auswahl nicht.

Scrollen Sie in der Vorschau der Anordnung. Erstellen, Drucken und Schließen bleiben erreichbar. Bearbeiten ist nur bei freigegebenen Änderungen möglich.

Bei geänderten Routen, Wartungs- und Reparaturformularen sowie Fahrtenschreiberintervallen erscheint beim Schließen oder Abbrechen eine Rückfrage. Mit Nein bearbeiten Sie weiter, mit Ja verwerfen Sie die Änderungen.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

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

<details>
<summary>Versionsverlauf</summary>

## Historical Current Test v10.28-r9 — Fahrzeugdokumentbericht bei kleinem Viewport

Im Bericht **„Status der Fahrzeugdokumente“** stehen Datum, zwei Filter, Zusammenfassung und Aktionen jetzt in getrennten Zeilen, sodass die bestätigten Bedienelemente im deterministischen Tk-Stress-Viewport 900×540 erreichbar bleiben. Berichtsdaten, Fristregeln, PDF/XLSX-Inhalt, Dateinamen-Helfer und Storage ändern sich nicht; #556 bleibt für physische DPI- und breitere manuelle UI-Abnahme offen.


## Historical Current Test 10.28-r6 — einheitliches Speichern von Berichten

Für P-5, **Status der Fahrzeugdokumente** und Arbeitszeitberichte wird zuerst **PDF — zum Drucken** oder **Excel — zur Bearbeitung** gewählt und danach nur **Speichern…** verwendet. In P-5 öffnet **Letzte Datei öffnen** die zuletzt erzeugte Datei des gewählten Formats. Die Speicherdialoge verwenden einheitlich „Kontrolle №340“. Berichtsinhalte und Berechnungen bleiben unverändert.

Taxo ist ein Desktop-Informationssystem für Verkehrsunternehmen. Es verbindet Personal, Fahrzeuge, Dienstpläne, Arbeitszeit, Fahrtenblätter, Anordnungen, Korrespondenz, Unterweisungen, Dokumente, Wartung, Tachographen, Berichte und Sicherungen in einem Arbeitsbereich.

</details>
