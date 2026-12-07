# Taxo-Dokumentation — Deutsch

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** **Stable/Latest = v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit denselben 8 kanonischen Assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/Integrität PASS. Test-Publisher #47823128673 und Stable-Promotion-Publisher #47826029577 waren erfolgreich; Promotion verwendete denselben Tag, dieselbe Quelle und dieselben Assets ohne Neubau oder Tag-Verschiebung. Vorheriger Stable / Rollback: **v10.28-r3**. r1 stellt direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** wieder her und behält **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** als zusätzlichen Weg. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für breitere/manuelle UX-Abnahme OPEN.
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
