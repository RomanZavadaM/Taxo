# Taxo — Produktstatus

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r3, exakte Produktquelle `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`, 8 kanonische Assets, prerelease=true; Publisher #46969384618 erfolgreich. Der Produktumfang von Issue #769 ist integriert; Recovery-Abschluss läuft.

## Funktionsstand
Taxo umfasst Personal/Fahrer, Arbeitszeitplanung und Ist-Daten, Routen/Fahrtenblätter, Anordnungen, Korrespondenz, Unterweisungen/Praktika, Fahrzeuge/Dokumentkontrolle, STOIR, analoge Tachographen, Berichte, Dokumentablage und Workspace-Sicherung/Wiederherstellung.

Der einheitliche Dokumentkatalog zeigt vorhandene quelleneigene Dateien, ohne eine zweite physische Dokumentdatenbank zu erzeugen. OCR/KI folgt ANALYZE → PROPOSE → REVIEW → ausdrücklichem APPLY; kein automatisches APPLY, Zusammenführen von Duplikaten oder physisches Umsortieren.

TCC-Fahrzeugzuordnungen sind many-to-many: ein Mitarbeiter kann mehreren Fahrzeugen zugeordnet sein; ein Fahrzeug kann 0, 1 oder mehrere TCC-Mitarbeiter haben. Die operative Fahrer↔Fahrzeug-Zuordnung bleibt getrennt.

## 10.27-r3
- exakter Release: `v10.27-r3`, START 1875/1875 + Windows/Win7/macOS + Defender/Integrität PASS;
- Stable bleibt 10.27-r1 bis zur ausdrücklichen Freigabe des Eigentümers.
- UI: uk/en/de/es/fr/ko/ja/zh-CN;
- gespeicherte Sprachauswahl, wirksam nach Neustart;
- Display↔Canonical-Mapping für speicherbare Auswahllisten;
- Windows/Windows 7 Installer in denselben acht Sprachen;
- aktuelle Benutzer-/Admin-/Systemdokumentation in allen Projektsprachen;
- Stable bleibt 10.27-r1 bis zur ausdrücklichen Freigabe des Eigentümers.
