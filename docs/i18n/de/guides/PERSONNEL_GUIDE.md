# Personalverwaltung

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 Assets; exact-source START **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #47823128673 SUCCESS. r1 behebt die in 10.28-r6/r7 eingeführte Navigationsregression: die direkten Hauptpunkte **Zeiterfassung**, **Dienstpläne** und **Berichte** sind wieder vorhanden. **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg erhalten. Regressionstests verlangen jetzt ausdrücklich die Hauptzugänge. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für den breiteren UX-/manuellen Abnahmerahmen OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Personalnavigation im Current Test 10.28-r6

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

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Gegenüber v10.27-r4 machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
