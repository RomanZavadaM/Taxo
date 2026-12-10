# Tachograph

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Taxo unterstützt Scans analoger Tachograph-Schaublätter als eigene Quellendomäne.

Ablauf: Fahrer/Fahrzeug/Datum wählen → Scan hinzufügen/öffnen → Erkennung nur als Kandidat verwenden → Intervalle prüfen/bearbeiten → bestätigte Intervalle speichern → Berichte/Statistik verwenden.

Der Scan liegt im Tachograph-Speicher und besitzt eine stabile Datensatz-ID. Der Dokumentkatalog zeigt ihn read-only und kann zum exakten Tachographdatensatz navigieren.

Automatische Erkennung ist kein bestätigter Fakt; verantwortliche Nutzer müssen vor Nutzung in der Arbeitszeitanalyse prüfen.

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Die Stable-Asset-Dateinamen auf GitHub verwenden das saubere Format `Taxo_v10_29_r8_...`, die veröffentlichten **Portable-ZIPs** erzeugen nach dem Entpacken jedoch weiterhin einen obersten Ordner mit `candidate_r8` im Namen. Dies ist ein bekanntes Verpackungsproblem von 10.29-r8, das beim finalen Release-Readiness-Audit gefunden wurde; `Taxo.exe` / `Taxo.app` melden weiterhin Version 10.29-r8.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
