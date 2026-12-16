# Schnellstart — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Entpacken Sie unter Windows das gesamte Portable-ZIP in einen eigenen Ordner und starten Sie Taxo.exe. Für Windows 7 gibt es eine eigene Version. Wählen Sie am Mac arm64 für Apple Silicon oder x86_64 für Intel.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

Wählen Sie im Fahrzeugdokumentenbericht PDF oder Excel und speichern Sie den Bericht. „Letzten öffnen“ öffnet die zuletzt in diesem Fenster gespeicherte Datei. Ein Formatwechsel oder ein abgebrochener Speichervorgang ändert die Auswahl nicht.

- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.

## Paket wählen

Windows bietet Setup und Portable; Windows 7 SP1 x64 nutzt das eigene Windows7_x64-Paket. macOS hat arm64/x86_64 Portable. START.bat ist hauptsächlich für Quelltests.

START.bat niemals direkt aus einem ZIP starten; zuerst vollständig entpacken.

## Erster Start
Wählen Sie einen getrennten Workspace, z. B. `TaxoData`. Dort liegen Datenbanken, Dokumente, Scans, Sicherungen, Output und Logs.

Befüllen Sie nacheinander: Unternehmensdaten, Mitarbeiter/Fahrer, Fahrzeuge, Routen, Dokumentnummerierung, Pläne und Arbeitszeit.

Vor realem Einsatz und vor Massenänderungen/Updates eine Sicherung erstellen.

## Sprache
Stable 10.29-r9 unterstützt Ukrainisch, Englisch, Deutsch, Spanisch, Französisch, Koreanisch, Japanisch und vereinfachtes Chinesisch. **Sprache** im Programmmenü wählen. Die Auswahl wird gespeichert und nach Neustart angewendet. Die Lokalisierung ändert nur die Anzeige und schreibt Arbeitsdaten oder offizielle ukrainische Ausgabedokumente nicht um.

## Gemeinsamer Speicher
Bei SMB/NAS gelten die Workspace-Sperren. Bei OneDrive/Dropbox/Google Drive Taxo auf dem ersten PC schließen, Synchronisierung abwarten und erst dann auf dem zweiten PC öffnen.

## Nach Updates
Start, Workspace, eine Personalrolle, einen Zeitdatensatz, ein Fahrzeugdokument, Katalog-Öffnen/Quelle und einen Backup/Restore-Test prüfen.
