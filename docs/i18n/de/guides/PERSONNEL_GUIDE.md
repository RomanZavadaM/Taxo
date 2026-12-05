# Personalverwaltung

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 05.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r7**, exakte Produktquelle `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 Assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47552575001 SUCCESS. r7 gleicht das Menü **„Bereiche“** an die Personal-Navigation an: in der normalen Navigation bleibt ein kanonischer Weg **„Personal“** → Register; doppelte Einträge **„Zeiterfassung“** und **„Fahrerplan“** werden nur aus diesem Menü entfernt, während Legacy/Core/Service-Routen und die Funktionen über Personal/Kompatibilitätswege erhalten bleiben. DB/Schema, Plan/Ist, Berechnungen, Storage/Backup, Berichtsinhalte, Dateinamen-Helfer und offizielle Formulare bleiben unverändert.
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
