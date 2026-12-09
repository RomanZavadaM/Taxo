# Taxo-Dokumentation — Deutsch

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 09.12.2026:** **Stable/Latest = v10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 sauber benannte Stable-Assets. **Current Test = v10.29-r6**, unveränderliche exakte Quelle `637356e7c5df694d68f4119e2231e696a8887308`, 8 Assets, prerelease=true; START **1990/1990 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS; Publisher #48389929945 / Lauf #156 SUCCESS. r6 ist ein begrenzter verhaltensneutraler Schritt für Issue #290: `format_hours`, `_month_export_items` und `_default_export_day_type` wurden aus `main.py` nach `src/taxo/report_export_values.py` verschoben; `main.py` 15.018 → 15.004 Zeilen. UI, DB/Schema, Plan/Ist, Berechnungen und Berichtsinhalte, Storage/Backup, offizielle Formulare und Nutzerdaten bleiben unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Dieser Baum enthält die aktuelle deutsche Dokumentation für Taxo. Die kanonische Sprache der Geschäftsdaten bleibt Ukrainisch; die Lokalisierung verändert nur die Anzeige.

- r5 ist ein Issue-#164-UX-Schritt: Format wählen + eine Speichern-Aktion für P-5, Fahrzeugdokumentstatus und Arbeitszeitberichte; Kontrolle №340 ist einheitlich benannt.
- r4 ist ein reiner Architektur-Schritt für Issue #290: Dauerwert-Helfer wurden nach `src/taxo/duration_values.py` verschoben; `main.py` 15.473 → 15.414; Verhalten und Datenverträge bleiben unverändert.
- r3 ist ein reines Architektur-Teilpaket für Issue #290: Routenplan-/Zeit-Helper wurden nach `src/taxo/route_schedule.py` verschoben; `main.py` 15.580 → 15.473; Verhalten, DB/Schema und Storage bleiben unverändert.

## Aktueller Release-Stand
- **Stable / Latest:** **10.29-r1**, exakte Quelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 unveränderte Assets, prerelease=false, GitHub Latest; Stable-Promotion #47826029577 SUCCESS.
- **Vorheriger Stable / Rollback:** 10.28-r3.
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
