# Taxo — Produktstatus

**Stable / Latest:** 10.27-r1. **Current Test:** 10.27-r4, exakte Produktquelle `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 kanonische Assets, prerelease=true; Publisher #47074674630 erfolgreich. Der r4-Schutz aus Issue #553 ist integriert; die manuelle Abnahme durch den Eigentümer bleibt erforderlich.

## 10.27-r4 — Schutz bei Teilnehmerbearbeitung
- vor dem Speichern von Rolle/Notiz prüft Taxo die aktive Anordnung erneut;
- ein veralteter Bearbeitungsdialog kann nach einem Registerwechsel nicht in die vorherige Anordnung schreiben;
- bestehende Tests für Hinzufügen/Suche/Bearbeiten/Entfernen/Wiederöffnen/Preview/DOCX/PDF/JPG/Backup→Restore bleiben bestehen;
- keine Änderung an DB/Schema, Plan/Ist, Storage oder eingefrorenem Teilnehmer-Snapshot;
- Stable bleibt 10.27-r1.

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
