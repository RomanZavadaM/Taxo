# Taxo-Dokumentation — Deutsch

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 05.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r7**, exakte Produktquelle `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 Assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47552575001 SUCCESS. r7 gleicht das Menü **„Bereiche“** an die Personal-Navigation an: in der normalen Navigation bleibt ein kanonischer Weg **„Personal“** → Register; doppelte Einträge **„Zeiterfassung“** und **„Fahrerplan“** werden nur aus diesem Menü entfernt, während Legacy/Core/Service-Routen und die Funktionen über Personal/Kompatibilitätswege erhalten bleiben. DB/Schema, Plan/Ist, Berechnungen, Storage/Backup, Berichtsinhalte, Dateinamen-Helfer und offizielle Formulare bleiben unverändert.
<!-- TAXO_RELEASE_STATE_END -->

Dieser Baum enthält die aktuelle deutsche Dokumentation für Taxo. Die kanonische Sprache der Geschäftsdaten bleibt Ukrainisch; die Lokalisierung verändert nur die Anzeige.

- r5 ist ein Issue-#164-UX-Schritt: Format wählen + eine Speichern-Aktion für P-5, Fahrzeugdokumentstatus und Arbeitszeitberichte; Kontrolle №340 ist einheitlich benannt.
- r4 ist ein reiner Architektur-Schritt für Issue #290: Dauerwert-Helfer wurden nach `src/taxo/duration_values.py` verschoben; `main.py` 15.473 → 15.414; Verhalten und Datenverträge bleiben unverändert.
- r3 ist ein reines Architektur-Teilpaket für Issue #290: Routenplan-/Zeit-Helper wurden nach `src/taxo/route_schedule.py` verschoben; `main.py` 15.580 → 15.473; Verhalten, DB/Schema und Storage bleiben unverändert.

## Aktueller Release-Stand
- **Stable / Latest:** 10.28-r3, exakte Quelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unveränderte Assets, prerelease=false, GitHub Latest; Promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r6, exakte Quelle `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, 8 Assets, prerelease=true; START 1924/1924 + Plattform-/Security-Gates PASS; Publisher #47541771131 SUCCESS.
- r1 entfernt die interne Snapshot-ID aus dem vorgeschlagenen DOCX-Dateinamen und verwendet Zeitstempel + Bearbeitungsrevision.
- Issue #164 bleibt offen; Issue #556 bleibt für manuelle DPI-/Navigationsprüfung offen.
- Vorheriger Test: 10.28-r2.
## Anleitungen
- [Schnellstart](guides/QUICK_START.md)
- [Benutzerhandbuch](guides/USER_MANUAL.md)
- [Administration und Sicherung](guides/ADMIN_GUIDE.md)
- [Personal](guides/PERSONNEL_GUIDE.md)
- [Berichte](guides/REPORTS_GUIDE.md)
- [Betrieb und STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [Tachograph](guides/TACHOGRAPH_GUIDE.md)
- [Fehlerbehebung](guides/TROUBLESHOOTING.md)

## System
- [Systemübersicht](SYSTEM_OVERVIEW.md)
- [Datenmodell und Speicherung](DATA_MODEL_AND_STORAGE.md)
- [Dokumentspeicherung und KI-Klassifizierung](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [Produktstatus](PRODUCT_STATUS.md)
- [Rechtliches und Urheberrecht](LEGAL_AND_COPYRIGHT.md)

Historische WORKLOGs, Release Notes und Audits bleiben Teil der kanonischen Projektgeschichte und werden nicht rückwirkend umgeschrieben.
