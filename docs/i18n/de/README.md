# Taxo-Dokumentation — Deutsch

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r10**, exakte Produktquelle `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 Assets; START 1944/1944, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47789161383 SUCCESS. r10 ist ein begrenzter Architektur-Schritt für Issue #290: die zwei reinen Datetime-Intervall-Helfer `_merge_dt_intervals` und `_subtract_dt_intervals` wurden aus `main.py` nach `src/taxo/datetime_intervals.py` verschoben; `main.py` 15.172 → 15.141 Zeilen. UI, DB/Schema, Plan/Ist, Attestierungsregeln, Storage/Backup, offizielle Formulare und Nutzerverhalten bleiben unverändert. Issue #290 bleibt OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Dieser Baum enthält die aktuelle deutsche Dokumentation für Taxo. Die kanonische Sprache der Geschäftsdaten bleibt Ukrainisch; die Lokalisierung verändert nur die Anzeige.

- r5 ist ein Issue-#164-UX-Schritt: Format wählen + eine Speichern-Aktion für P-5, Fahrzeugdokumentstatus und Arbeitszeitberichte; Kontrolle №340 ist einheitlich benannt.
- r4 ist ein reiner Architektur-Schritt für Issue #290: Dauerwert-Helfer wurden nach `src/taxo/duration_values.py` verschoben; `main.py` 15.473 → 15.414; Verhalten und Datenverträge bleiben unverändert.
- r3 ist ein reines Architektur-Teilpaket für Issue #290: Routenplan-/Zeit-Helper wurden nach `src/taxo/route_schedule.py` verschoben; `main.py` 15.580 → 15.473; Verhalten, DB/Schema und Storage bleiben unverändert.

## Aktueller Release-Stand
- **Stable / Latest:** 10.28-r3, exakte Quelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 unveränderte Assets, prerelease=false, GitHub Latest; Promotion #47406626938 SUCCESS.
- **Current Test:** v10.28-r9, exakte Quelle `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 Assets, prerelease=true; START 1938/1938 + Plattform-/Security-Gates PASS; Publisher #47690626094 SUCCESS.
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
