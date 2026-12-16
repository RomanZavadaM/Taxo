# Fehlerbehebung

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Wenn die gespeicherte Datei nicht geöffnet wird, prüfen Sie den angezeigten Pfad. Öffnen Sie sie im Ordner oder versuchen Sie es im Bericht erneut.

Wählen Sie im Fahrzeugdokumentenbericht PDF oder Excel und speichern Sie den Bericht. „Letzten öffnen“ öffnet die zuletzt in diesem Fenster gespeicherte Datei. Ein Formatwechsel oder ein abgebrochener Speichervorgang ändert die Auswahl nicht.

Bei geänderten Routen, Wartungs- und Reparaturformularen sowie Fahrtenschreiberintervallen erscheint beim Schließen oder Abbrechen eine Rückfrage. Mit Nein bearbeiten Sie weiter, mit Ja verwerfen Sie die Änderungen.

Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.

**Taxo startet nicht:** vollständiges Paket entpacken/installieren; START.bat nicht aus ZIP starten.

**Workspace nicht verfügbar:** Pfad, Schreibrechte und Workspace-Lock prüfen. Bei synchronisierten Ordnern Synchronisierung abwarten und Parallelbetrieb vermeiden.

**Dokumentkopie fehlt:** Ein Datenbankpfad beweist keine vorhandenen Bytes. Verwalteten Ordner und Vollbackup prüfen; ohne Quelle/Backup kann die Originaldatei nicht rekonstruiert werden.

**Bericht ohne Ist:** Plan und Ist sind getrennt; Ist erfassen/bestätigen oder eine ausdrücklich erlaubte Planübernahme wählen.

**Sprache ändert sich nicht:** 10.27-r3 wendet die gespeicherte Sprache nach Neustart an.

**Falsche Installer-Sprache:** Installer neu starten und eine der acht Sprachen wählen. Die Programmsprache wird separat in Taxo gewählt.

Nach Update: Start, Workspace, Mitarbeiterrolle, Fahrzeugdokument, Zeittag, Katalog-Navigation und Backup/Restore prüfen.

## Windows Defender / SmartScreen

Laden Sie fertige Builds nur aus dem offiziellen Stable-Release und prüfen Sie SHA-256 gegen `SHA256SUMS_v10_29_r9.txt`. Defender oder SmartScreen nicht global deaktivieren. Wenn Windows eine Datei blockiert oder in Quarantäne verschiebt, zuerst die Prüfsumme kontrollieren und **Windows-Sicherheit → Schutzverlauf** prüfen. Eine SmartScreen-Warnung nur bei einer verifizierten Datei aus dem offiziellen Release umgehen; bei abweichender SHA-256 nicht starten.

## macOS blockiert die Anwendung

ZIP vollständig entpacken. Wenn Gatekeeper `Taxo.app` blockiert, Herkunft aus dem offiziellen Stable-Release und Prüfsumme prüfen, danach **Control-Klick → Öffnen** oder **Systemeinstellungen → Datenschutz & Sicherheit → Dennoch öffnen** verwenden. Den macOS-Schutz nicht global deaktivieren.

## Portable-Ordner verschoben oder Daten fehlen scheinbar

Das Verschieben des Programmordners darf den getrennten Workspace weder verschieben noch löschen. Bei einer leeren Datenbank nach dem Verschieben keine Daten neu eingeben, sondern zuerst den ausgewählten Workspace prüfen. Für einen Umzug auf einen anderen Computer **Vollständige Kopie / Übertragung** verwenden.

## Backup lässt sich nicht öffnen oder Restore schlägt fehl

Backup nicht manuell über einen aktiven Workspace entpacken und keine einzelnen SQLite-Dateien ersetzen. Mit Taxo in einen neuen/leeren Ordner wiederherstellen. Bei beschädigtem Archiv, fehlgeschlagener Integritätsprüfung oder fehlender verwalteter Datei eine andere geprüfte Sicherung verwenden; Taxo meldet solche Verluste absichtlich.

## Logs und sichere Diagnosedaten

Technische Logs liegen im Workspace-Ordner `Logs`; bei Fehlern auch `Taxo_errors.log` prüfen. Für die Diagnose reichen normalerweise Taxo-Version, OS/Architektur, genaue Schritte, Fehlermeldung/Screenshot und die passende Logdatei. Keine Arbeitsdatenbank, Scans oder personenbezogenen Dokumente in einem öffentlichen Issue veröffentlichen.
