# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo ist ein Desktop-System für Transportunternehmen: Personal und Fahrzeuge, Dienstpläne und Arbeitszeit, Fahrtenblätter, Anordnungen, Dokumente, Korrespondenz, Wartung, Berichte, TCC-Fahrzeugmeldungen und Sicherungen.

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

## Herunterladen · 10.29-r9

[Windows x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows_x64_Portable.zip) · [Windows x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows_x64.exe) · [Windows 7 x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows7_x64_Portable.zip) · [Windows 7 x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows7_x64.exe) · [macOS Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_arm64_Portable.zip) · [macOS Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_x86_64_Portable.zip) · [START](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_START.zip) · [SHA-256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/SHA256SUMS_v10_29_r9.txt)

Entpacken Sie unter Windows das gesamte Portable-ZIP in einen eigenen Ordner und starten Sie Taxo.exe. Für Windows 7 gibt es eine eigene Version. Wählen Sie am Mac arm64 für Apple Silicon oder x86_64 für Intel.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

## Taxo 10.29-r9

Wählen Sie im Fahrzeugdokumentenbericht PDF oder Excel und speichern Sie den Bericht. „Letzten öffnen“ öffnet die zuletzt in diesem Fenster gespeicherte Datei. Ein Formatwechsel oder ein abgebrochener Speichervorgang ändert die Auswahl nicht.

Scrollen Sie in der Vorschau der Anordnung. Erstellen, Drucken und Schließen bleiben erreichbar. Bearbeiten ist nur bei freigegebenen Änderungen möglich.

Bei geänderten Routen, Wartungs- und Reparaturformularen sowie Fahrtenschreiberintervallen erscheint beim Schließen oder Abbrechen eine Rückfrage. Mit Nein bearbeiten Sie weiter, mit Ja verwerfen Sie die Änderungen.

## Sprachunterstützung

Taxo 10.29-r9 bietet die Programmoberfläche auf **Ukrainisch, Englisch, Deutsch, Spanisch, Französisch, Koreanisch, Japanisch und vereinfachtem Chinesisch**. Die Sprachauswahl befindet sich im Programmmenü; die Auswahl wird gespeichert und nach einem Neustart von Taxo wirksam.

Ukrainisch bleibt die kanonische Sprache der gespeicherten Geschäftswerte. Die Lokalisierung betrifft nur die Anzeige und schreibt keine SQLite-Werte, Plan/Ist-Daten oder Benutzerdateien um. Die Installer für Windows und Windows 7 unterstützen dieselben acht Sprachen. Die aktuelle Benutzer- und Administrationsdokumentation wird in allen Projektsprachen gepflegt.

## Daten und Dokumentation

Datenbanken und Dokumente in einem getrennten Arbeitsbereich speichern und vor Updates sichern. Benutzer-Datenbanken, Scans und persönliche Dokumente sind nicht Bestandteil des Releases.

[Benutzerhandbuch (Ukrainisch)](../guides/USER_MANUAL.md) · [Schnellstart (Ukrainisch)](../guides/QUICK_START.md) · [Release-Verlauf](../releases/RELEASE_INDEX.md)

Entwicklung/Recovery beginnt mit [START_HERE.md](../../START_HERE.md). Maßgeblich sind der ukrainische README und der aktuelle GitHub-Stand.

[Deutsche Dokumentation](de/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Alle Rechte vorbehalten. [LICENSE](../../LICENSE.md).

<details>
<summary>Versionsverlauf</summary>

## Änderungen in 10.28-r6

10.28-r6 ist ein begrenzter UX-Schritt für Issue #164. Im Personalbereich gibt es auf oberster Ebene nur noch einen klaren sichtbaren Einstieg **Personal**; darin stehen **Register / Planung / Zeiterfassung / Berichte** zur Verfügung. Der bestehende Fahrerplan bleibt über **Personal → Planung** erreichbar. Legacy/Core/Service-Routen bleiben intern aus Kompatibilitätsgründen erhalten. DB/Schema, Plan/Ist, Arbeitszeitberechnungen, Storage/Backup, Berichtsinhalte, Dateinamen-Helfer und offizielle Formulare bleiben unverändert. Issue #164 bleibt für die spätere Trennung Einfach/Erweitert und manuelle UI-Abnahme offen.

## Änderungen in 10.28-r3

10.28-r3 ist ein verhaltensneutrales Architektur-Teilpaket für Issue #290. `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` und `route_schedule_to_text` wurden gemeinsam aus `main.py` in das reine Modul `src/taxo/route_schedule.py` verschoben, ohne Zeitlogik zu duplizieren. Die bisherigen `main.<name>`-Namen bleiben per Import/Re-Export verfügbar. `main.py` wurde von 15.580 auf 15.473 Zeilen reduziert. UI/Geschäftsverhalten, DB/Schema, Plan/Ist, Storage/Backup, Benutzerdaten und offizielle ukrainische Ausgaben bleiben unverändert.

## Änderungen in 10.28-r2

Beim Export eines vorbereiteten DOCX enthält der vorgeschlagene Dateiname nicht mehr die letzten 8 Zeichen der internen `snapshot_id`. Neues Format: `<Titel>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`; alte oder ungültige Zeitwerte verwenden `дата-невідома`. Beide Exportansichten verwenden geprüfte `created_at` und `edit_revision`. Snapshot/Provenienz, Store/Index/Katalog, DB/Schema und DOCX-Inhalt bleiben unverändert.
## Änderungen in 10.27-r10

Unter **Dokumente → bearbeitbare DOCX-Kopie erstellen** schlägt Taxo nicht mehr `_edit` oder `Taxo_document_edit.docx` vor. Bekannte Quelle: `<Originalname>_копія-для-редагування.docx`; Fallback: `Підготовлений_документ_копія-для-редагування.docx`. DOCX-Inhalt, Snapshot, Katalog/Speicher, DB/Schema sowie Plan/Ist bleiben unverändert.

## Änderungen in 10.27-r9

Unter **Personal → Einfacher Arbeitsplan** enthält der vorgeschlagene PDF/XLSX-Dateiname für einen einzelnen Mitarbeiter ohne Namen nicht mehr das technische `ID-...`. Wenn eine Personalnummer vorhanden ist, verwendet Taxo `працівник-<Personalnummer>`; fehlen sowohl Name als auch Personalnummer, wird `працівник-<Taxo-ID>` verwendet. Dateinamen für Mitarbeiter mit Namen sowie Mehrfachauswahlen bleiben unverändert. Planinhalte, PDF/XLSX-Inhalte, DB/Schema, Plan/Ist, Speicher/Backup und offizielle ukrainische Ausgaben ändern sich nicht.

## Änderungen in r8

In **Kontrolle №340 / Bilanz eines Fahrers** entspricht der vorgeschlagene PDF-Dateiname jetzt dem Funktionsnamen und dem gemeinsamen UX-Standard: `Контроль_340_YYYY-MM_<Name>.pdf` statt `Аналіз_340_<Name>_YYYY_MM.pdf`. Berechnungen, PDF-Inhalt, Fahrer-/Monatsauswahl, DB/Schema, Plan/Ist, Storage/Backup und offizielle ukrainische Ausgaben bleiben unverändert. Issue #164 bleibt für die breitere UX-/Berichtsnamen-Linie offen.

## Änderungen in r7

Im **Fahrzeugdokumente → Statusbericht** enthält der vorgeschlagene PDF/XLSX-Dateiname jetzt Berichtsdatum, Fahrzeugbereich (im Einsatz/alle) und Statusbereich (Probleme/alle). Die vier Filterkombinationen erhalten unterschiedliche lesbare Namen und können sich nicht mehr versehentlich überschreiben. Berichtsinhalte/Filter, DB/Schema, Geschäftsregeln, Storage/Backup und offizielle ukrainische Ausgaben bleiben unverändert. Issue #164 bleibt für die breitere UX-/Berichtsnamen-Linie offen.

## Änderungen in r6

Unter **Anordnungen → Teilnehmer / Fahrzeuge** passen sich Auswahlhinweis und Identität im Bearbeitungsdialog jetzt dynamisch an die tatsächliche Containerbreite an. Live-Tk-Regression prüft den Picker bei 760×520 und den Bearbeitungsdialog bei 520×240 einschließlich erreichbarer Hauptaktionen. Dies ist nur eine UI-Änderung: DB/Schema, Geschäftslogik, Storage und offizielle ukrainische Ausgabedokumente bleiben unverändert. Issue #556 bleibt für die breitere manuelle DPI-/Navigationsabnahme offen.

## Änderungen in r5

Unter **Personal → Berichte → P-5-Zeiterfassung** unterscheiden die Dateinamen jetzt die beiden Personengruppen: `Табель_П5_YYYY-MM_активні-працівники.*` und `Табель_П5_YYYY-MM_усі-працівники.*`. Geändert wird nur der vorgeschlagene Ausgabedateiname; Inhalt von P-5, Plan/Ist, Datenbank, Storage und Backup bleiben unverändert. Issue #164 bleibt für die breitere UX-Linie offen.

## Änderungen in r4

r4 härtet **Anordnungen → Teilnehmer / Fahrzeuge** ab. Vor dem Speichern einer Rolle oder Notiz prüft Taxo die aktive Anordnung erneut. Wenn sich die Auswahl im Register bei geöffnetem Bearbeitungsdialog geändert hat, verweigert der alte Dialog das Schreiben, lässt die ursprüngliche Zeile unverändert und fordert zum erneuten Öffnen der Bearbeitung auf. Die vorhandene Regression deckt bereits Hinzufügen/Suche/Bearbeiten/Entfernen/erneutes Öffnen/Preview/DOCX/PDF/JPG und Backup→Restore ab. Issue #553 ist nach der ausdrücklichen Abnahme durch den Eigentümer und der Stable-Promotion als abgeschlossen geschlossen.

## Änderungen in r2

r2 ändert das Verhalten nicht: `parse_attestation_period` und `format_attestation_period` wurden aus `main.py` nach `src/taxo/attestation_period.py` verschoben. `main.py` wurde von 15.597 auf 15.579 Zeilen reduziert. Der Routen-Parser wurde nicht verschoben und die gemeinsame `time_to_minutes`-Logik nicht dupliziert.

## Änderungen in r1

r1 führt eine verhaltensneutrale Extraktion aus: `waybill_date_range_label` und `waybill_time_label` wurden aus `main.py` nach `src/taxo/waybill_datetime.py` verschoben. `main.py` wurde von 15.617 auf 15.597 Zeilen verkleinert. Die bisherigen `main.<function>`-Namen bleiben per Import/Re-Export verfügbar.

Datenbankschema, Plan/Ist, Storage und Benutzerdaten ändern sich in r1 nicht. Die vorherige r10-Extraktion von Kilometerzähler/Fahrleistung bleibt in `src/taxo/waybill_odometer.py`; Dokumentkatalog und source-owned Dokumentfunktionen bleiben unverändert.

</details>
