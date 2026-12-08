# Personalverwaltung

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 08.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r3**, unveränderliche exakte Quelle `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 Assets, prerelease=true; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48076529394 / Lauf #153 SUCCESS. r3 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `monthly_shift_report_filename`, `_monthly_shift_print_cell` und `_split_month_days_a4` wurden aus `main.py` nach `src/taxo/monthly_shift_values.py` verschoben; `main.py` 15.120 → 15.057 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Verwenden Sie den einzigen Top-Level-Einstieg **Personal**. Darin wechseln Sie zwischen **Register / Planung / Zeiterfassung / Berichte**. Der bestehende Fahrerplan bleibt über **Personal → Planung** erreichbar. Legacy/Core/Service-Routen bleiben intern aus Kompatibilitätsgründen erhalten; Personaldaten, Plan/Ist-Regeln und Berechnungen ändern sich nicht.


## P-5-Berichts-UX seit 10.28-r5 (auch in r6 aktuell)

Unter Personal → Berichte Format **PDF — zum Drucken** oder **Excel — zur Bearbeitung** wählen und einmal **Speichern…** verwenden. **Letzte Datei öffnen** folgt dem gewählten Format. P-5-Daten, Plan/Ist-Regeln und Berichtsinhalte bleiben unverändert.

## Mitarbeiter
Mitarbeiter einmal anlegen. Stammdaten und Spezialrollen sind getrennt; Rollen besitzen Datumsbereiche und erhalten die Historie. Mehrere Rollen sind möglich, wenn Zeitintervalle nicht kollidieren.

## Registerdaten
Unterstützte offizielle XLSX-Dateien werden automatisch erkannt und vor Anwendung angezeigt. Modi: nur abgleichen, leere Felder ergänzen oder konfliktfreie Änderungen übernehmen. Leere externe Werte löschen lokale Daten nicht.

## Dokumente
„Erforderlich“ und „Frist überwachen“ sind unabhängig. Verwaltete Kopien liegen in `Data/EmployeeDocuments`. Das Archivieren einer alten Version hebt die Anforderung nicht auf.

## Planung
Monatsplan unterstützt u. a. Mo–Fr, 2/2, 3/3, täglich und gewählte Wochentage. Detailplanung unterstützt Rollen, genaue Zeiten, D+, Orte und eigene Zyklen. Ist-Daten/Abwesenheiten werden nicht still überschrieben.

Fahrer-Routenplanung bleibt spezialisiert und getrennt. Mitarbeiter-PDF/Excel enthält nur explizit ausgewählte Personen.

## Arbeitszeitmodelle/Abwesenheiten
Normen sind nicht pauschal acht Stunden. Abwesenheiten haben im Zeitblatt Vorrang, ohne historischen Plan zu löschen.

## P-5/Bilanzen
Plan und Ist bleiben unterscheidbar. Bei Plan ohne Ist entscheidet der Nutzer ausdrücklich über eine mögliche Planübernahme in den Bericht.

## Stable 10.29-r1 — Aktualisierung

- Stable/Latest ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r1_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
