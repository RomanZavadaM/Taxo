# Taxo — Systemübersicht

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 05.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r7**, exakte Produktquelle `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 Assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47552575001 SUCCESS. r7 gleicht das Menü **„Bereiche“** an die Personal-Navigation an: in der normalen Navigation bleibt ein kanonischer Weg **„Personal“** → Register; doppelte Einträge **„Zeiterfassung“** und **„Fahrerplan“** werden nur aus diesem Menü entfernt, während Legacy/Core/Service-Routen und die Funktionen über Personal/Kompatibilitätswege erhalten bleiben. DB/Schema, Plan/Ist, Berechnungen, Storage/Backup, Berichtsinhalte, Dateinamen-Helfer und offizielle Formulare bleiben unverändert.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — einheitliches Speichern von Berichten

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
