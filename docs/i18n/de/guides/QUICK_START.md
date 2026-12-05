# Schnellstart — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 05.12.2026:** Stable/Latest ist **v10.28-r3**. Current Test ist **v10.28-r7**, exakte Produktquelle `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 Assets; START 1929/1929, Windows/Windows 7/macOS Intel+ARM sowie Defender/Integrität sind PASS; Publisher #47552575001 SUCCESS. r7 gleicht das Menü **„Bereiche“** an die Personal-Navigation an: in der normalen Navigation bleibt ein kanonischer Weg **„Personal“** → Register; doppelte Einträge **„Zeiterfassung“** und **„Fahrerplan“** werden nur aus diesem Menü entfernt, während Legacy/Core/Service-Routen und die Funktionen über Personal/Kompatibilitätswege erhalten bleiben. DB/Schema, Plan/Ist, Berechnungen, Storage/Backup, Berichtsinhalte, Dateinamen-Helfer und offizielle Formulare bleiben unverändert.
<!-- TAXO_RELEASE_STATE_END -->

## Paket wählen
Für reguläre Arbeit verwenden Sie **Stable/Latest 10.28-r3**. Current Test ist v10.28-r6; Stable/Latest bleibt v10.28-r3.

Windows bietet Setup und Portable; Windows 7 SP1 x64 nutzt das eigene Windows7_x64-Paket. macOS hat arm64/x86_64 Portable. START.bat ist hauptsächlich für Quelltests.

START.bat niemals direkt aus einem ZIP starten; zuerst vollständig entpacken.

## Erster Start
Wählen Sie einen getrennten Workspace, z. B. `TaxoData`. Dort liegen Datenbanken, Dokumente, Scans, Sicherungen, Output und Logs.

Befüllen Sie nacheinander: Unternehmensdaten, Mitarbeiter/Fahrer, Fahrzeuge, Routen, Dokumentnummerierung, Pläne und Arbeitszeit.

Vor realem Einsatz und vor Massenänderungen/Updates eine Sicherung erstellen.

## Sprache
Stable 10.28-r3 unterstützt Ukrainisch, Englisch, Deutsch, Spanisch, Französisch, Koreanisch, Japanisch und vereinfachtes Chinesisch. **Sprache** im Programmmenü wählen. Die Auswahl wird gespeichert und nach Neustart angewendet. Die Lokalisierung ändert nur die Anzeige und schreibt Arbeitsdaten oder offizielle ukrainische Ausgabedokumente nicht um.

## Gemeinsamer Speicher
Bei SMB/NAS gelten die Workspace-Sperren. Bei OneDrive/Dropbox/Google Drive Taxo auf dem ersten PC schließen, Synchronisierung abwarten und erst dann auf dem zweiten PC öffnen.

## Nach Updates
Start, Workspace, eine Personalrolle, einen Zeitdatensatz, ein Fahrzeugdokument, Katalog-Öffnen/Quelle und einen Backup/Restore-Test prüfen.

## Stable 10.28-r3 — Aktualisierung

- Stable / Latest ist **v10.28-r3**, exakte Produktquelle `18a3109524e5ca935d05e89f65baf6f9171d1747`, mit 8 geprüften Assets.
- Innerhalb der 10.28-Linie machen r1/r2 die vorgeschlagenen Dateinamen für vorbereitete DOCX/PDF lesbar und entfernen interne IDs; r3 ist rein architektonisch und verschiebt Routenplan-/Zeit-Helper nach `src/taxo/route_schedule.py`.
- r3 ändert weder UI-/Geschäftsverhalten noch DB/Schema, Plan/Fakt, Workspace/Storage, Benutzerdaten oder offizielle ukrainische Ausgabedokumente.
- Workspace-Daten bleiben außerhalb des Releases. Vor einem Update ein Backup erstellen; keine Datenmigration ist erforderlich.
