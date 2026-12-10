# Taxo — Administration

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

## Workspace
Der Workspace enthält alle veränderlichen Daten und bleibt getrennt von Programmdateien. Lokal, SMB/NAS oder synchronisiert ist möglich; gemäß Workspace-Lock darf nur eine Taxo-Instanz gleichzeitig Eigentümer sein.

Bei Cloud-Synchronisierung niemals parallel auf zwei Rechnern arbeiten.

## Sicherungen
Regelmäßige leichte Sicherungen und periodische Vollkopien. Vor Update, Massenimport oder größeren Korrekturen sichern. Restore prüft Datenbanken und verwaltete Dateien.

## Updates
Programmbinaries aktualisieren, ohne den Workspace zu ersetzen. Danach Start, Workspace, Personal, Fahrzeugdokumente, Zeiterfassung, Katalog und Backup prüfen.

## Sprachen
10.27-r3 speichert die UI-Locale als Einstellung. Eine Sprachänderung migriert oder übersetzt die Datenbank nicht.

## Sicherheit
Nur offizielle GitHub-Assets nutzen und SHA-256 prüfen. Windows/Win7-Pakete durchlaufen Malware- und Integrity-Gates. Neue Abhängigkeiten müssen die Lizenzpolitik erfüllen; PyMuPDF/fitz ist verboten.

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Die Stable-Asset-Dateinamen auf GitHub verwenden das saubere Format `Taxo_v10_29_r8_...`, die veröffentlichten **Portable-ZIPs** erzeugen nach dem Entpacken jedoch weiterhin einen obersten Ordner mit `candidate_r8` im Namen. Dies ist ein bekanntes Verpackungsproblem von 10.29-r8, das beim finalen Release-Readiness-Audit gefunden wurde; `Taxo.exe` / `Taxo.app` melden weiterhin Version 10.29-r8.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
