# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo startet nicht:** vollständiges Paket entpacken/installieren; START.bat nicht aus ZIP starten.

**Workspace nicht verfügbar:** Pfad, Schreibrechte und Workspace-Lock prüfen. Bei synchronisierten Ordnern Synchronisierung abwarten und Parallelbetrieb vermeiden.

**Dokumentkopie fehlt:** Ein Datenbankpfad beweist keine vorhandenen Bytes. Verwalteten Ordner und Vollbackup prüfen; ohne Quelle/Backup kann die Originaldatei nicht rekonstruiert werden.

**Bericht ohne Ist:** Plan und Ist sind getrennt; Ist erfassen/bestätigen oder eine ausdrücklich erlaubte Planübernahme wählen.

**Sprache ändert sich nicht:** 10.27-r3 wendet die gespeicherte Sprache nach Neustart an.

**Falsche Installer-Sprache:** Installer neu starten und eine der acht Sprachen wählen. Die Programmsprache wird separat in Taxo gewählt.

Nach Update: Start, Workspace, Mitarbeiterrolle, Fahrzeugdokument, Zeittag, Katalog-Navigation und Backup/Restore prüfen.

## Windows Defender / SmartScreen

Laden Sie fertige Builds nur aus dem offiziellen Stable-Release und prüfen Sie SHA-256 gegen `SHA256SUMS_v10_29_r8.txt`. Defender oder SmartScreen nicht global deaktivieren. Wenn Windows eine Datei blockiert oder in Quarantäne verschiebt, zuerst die Prüfsumme kontrollieren und **Windows-Sicherheit → Schutzverlauf** prüfen. Eine SmartScreen-Warnung nur bei einer verifizierten Datei aus dem offiziellen Release umgehen; bei abweichender SHA-256 nicht starten.

## macOS blockiert die Anwendung

ZIP vollständig entpacken. Wenn Gatekeeper `Taxo.app` blockiert, Herkunft aus dem offiziellen Stable-Release und Prüfsumme prüfen, danach **Control-Klick → Öffnen** oder **Systemeinstellungen → Datenschutz & Sicherheit → Dennoch öffnen** verwenden. Den macOS-Schutz nicht global deaktivieren.

## Portable-Ordner verschoben oder Daten fehlen scheinbar

Das Verschieben des Programmordners darf den getrennten Workspace weder verschieben noch löschen. Bei einer leeren Datenbank nach dem Verschieben keine Daten neu eingeben, sondern zuerst den ausgewählten Workspace prüfen. Für einen Umzug auf einen anderen Computer **Vollständige Kopie / Übertragung** verwenden.

## Backup lässt sich nicht öffnen oder Restore schlägt fehl

Backup nicht manuell über einen aktiven Workspace entpacken und keine einzelnen SQLite-Dateien ersetzen. Mit Taxo in einen neuen/leeren Ordner wiederherstellen. Bei beschädigtem Archiv, fehlgeschlagener Integritätsprüfung oder fehlender verwalteter Datei eine andere geprüfte Sicherung verwenden; Taxo meldet solche Verluste absichtlich.

## Logs und sichere Diagnosedaten

Technische Logs liegen im Workspace-Ordner `Logs`; bei Fehlern auch `Taxo_errors.log` prüfen. Für die Diagnose reichen normalerweise Taxo-Version, OS/Architektur, genaue Schritte, Fehlermeldung/Screenshot und die passende Logdatei. Keine Arbeitsdatenbank, Scans oder personenbezogenen Dokumente in einem öffentlichen Issue veröffentlichen.


## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Die Stable-Asset-Dateinamen auf GitHub verwenden das saubere Format `Taxo_v10_29_r8_...`, die veröffentlichten **Portable-ZIPs** erzeugen nach dem Entpacken jedoch weiterhin einen obersten Ordner mit `candidate_r8` im Namen. Dies ist ein bekanntes Verpackungsproblem von 10.29-r8, das beim finalen Release-Readiness-Audit gefunden wurde; `Taxo.exe` / `Taxo.app` melden weiterhin Version 10.29-r8.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
