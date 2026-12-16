# Personalverwaltung

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Legen Sie pro Person einen Datensatz an. Hinterlegen Sie dort Rollen mit Gültigkeitsdaten. Prüfen Sie vor dem Erstellen von P-5 den Monat und die Ist-Stunden.

Wählen Sie beim Stundenzettel P-5 das Format und speichern Sie den Bericht. „Letzten öffnen“ zeigt die Datei erneut an.

Scrollen Sie in der Vorschau der Anordnung. Erstellen, Drucken und Schließen bleiben erreichbar. Bearbeiten ist nur bei freigegebenen Änderungen möglich.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.


## P-5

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
