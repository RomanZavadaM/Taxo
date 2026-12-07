# Schnellstart — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Release-Stand — 07.12.2026:** **Stable/Latest = v10.29-r1**, exakte Produktquelle `f91b204013de3eed8ce475dd88cfb422e39dffdf`, mit denselben 8 kanonischen Assets. START **1949/1949 PASS**; Windows/Windows 7/macOS Intel+ARM SUCCESS; Defender/Integrität PASS. Test-Publisher #47823128673 und Stable-Promotion-Publisher #47826029577 waren erfolgreich; Promotion verwendete denselben Tag, dieselbe Quelle und dieselben Assets ohne Neubau oder Tag-Verschiebung. Vorheriger Stable / Rollback: **v10.28-r3**. r1 stellt direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** wieder her und behält **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** als zusätzlichen Weg. DB/Schema, Plan/Ist, Storage/Backup und offizielle Formulare bleiben unverändert. Issues #164/#556 bleiben für breitere/manuelle UX-Abnahme OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Paket wählen
Für reguläre Arbeit verwenden Sie **Stable/Latest 10.28-r3**. Current Test ist v10.28-r9; Stable/Latest bleibt v10.28-r3.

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
