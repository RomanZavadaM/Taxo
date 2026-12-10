# Schnellstart — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Paket wählen

Windows bietet Setup und Portable; Windows 7 SP1 x64 nutzt das eigene Windows7_x64-Paket. macOS hat arm64/x86_64 Portable. START.bat ist hauptsächlich für Quelltests.

START.bat niemals direkt aus einem ZIP starten; zuerst vollständig entpacken.

## Erster Start
Wählen Sie einen getrennten Workspace, z. B. `TaxoData`. Dort liegen Datenbanken, Dokumente, Scans, Sicherungen, Output und Logs.

Befüllen Sie nacheinander: Unternehmensdaten, Mitarbeiter/Fahrer, Fahrzeuge, Routen, Dokumentnummerierung, Pläne und Arbeitszeit.

Vor realem Einsatz und vor Massenänderungen/Updates eine Sicherung erstellen.

## Sprache
Stable 10.29-r8 unterstützt Ukrainisch, Englisch, Deutsch, Spanisch, Französisch, Koreanisch, Japanisch und vereinfachtes Chinesisch. **Sprache** im Programmmenü wählen. Die Auswahl wird gespeichert und nach Neustart angewendet. Die Lokalisierung ändert nur die Anzeige und schreibt Arbeitsdaten oder offizielle ukrainische Ausgabedokumente nicht um.

## Gemeinsamer Speicher
Bei SMB/NAS gelten die Workspace-Sperren. Bei OneDrive/Dropbox/Google Drive Taxo auf dem ersten PC schließen, Synchronisierung abwarten und erst dann auf dem zweiten PC öffnen.

## Nach Updates
Start, Workspace, eine Personalrolle, einen Zeitdatensatz, ein Fahrzeugdokument, Katalog-Öffnen/Quelle und einen Backup/Restore-Test prüfen.

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Veröffentlichte Stable-Pakete verwenden saubere Namen `Taxo_v10_29_r8_...` ohne den internen Marker `candidate`. Die 7 ZIP/EXE/START-Assets wurden nicht neu gebaut und behalten dieselben Asset-IDs/SHA-256; nur das Checksum-Manifest wurde für die neuen Dateinamen aktualisiert.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r1 benötigt keine Datenmigration.
