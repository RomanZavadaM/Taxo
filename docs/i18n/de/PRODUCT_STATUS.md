# Taxo — Produktstatus

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r2. **Kandidat in Entwicklung:** 10.27-r3 Lokalisierung (Issue #769).

## Funktionsstand
Taxo umfasst Personal/Fahrer, Arbeitszeitplanung und Ist-Daten, Routen/Fahrtenblätter, Anordnungen, Korrespondenz, Unterweisungen/Praktika, Fahrzeuge/Dokumentkontrolle, STOIR, analoge Tachographen, Berichte, Dokumentablage und Workspace-Sicherung/Wiederherstellung.

Der einheitliche Dokumentkatalog zeigt vorhandene quelleneigene Dateien, ohne eine zweite physische Dokumentdatenbank zu erzeugen. OCR/KI folgt ANALYZE → PROPOSE → REVIEW → ausdrücklichem APPLY; kein automatisches APPLY, Zusammenführen von Duplikaten oder physisches Umsortieren.

TCC-Fahrzeugzuordnungen sind many-to-many: ein Mitarbeiter kann mehreren Fahrzeugen zugeordnet sein; ein Fahrzeug kann 0, 1 oder mehrere TCC-Mitarbeiter haben. Die operative Fahrer↔Fahrzeug-Zuordnung bleibt getrennt.

## 10.27-r3
- UI: uk/en/de/es/fr/ko/ja/zh-CN;
- gespeicherte Sprachauswahl, wirksam nach Neustart;
- Display↔Canonical-Mapping für speicherbare Auswahllisten;
- Windows/Windows 7 Installer in denselben acht Sprachen;
- aktuelle Benutzer-/Admin-/Systemdokumentation in allen Projektsprachen;
- Stable bleibt 10.27-r1 bis zur ausdrücklichen Freigabe des Eigentümers.
