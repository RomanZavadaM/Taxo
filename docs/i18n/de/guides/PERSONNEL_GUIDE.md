# Personalverwaltung

<!-- TAXO_RELEASE_STATE_START -->
> **Versionsstand — 10.12.2026:** **Stable/Latest = v10.29-r8**, unveränderliche exakte Quelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 sauber benannte Stable-Assets, prerelease=false, GitHub Latest. **Vorheriges Stable / Rollback = v10.29-r1**. Derzeit gibt es keinen neueren Current Test. Stable-Promotion Publisher #48631111429 / Lauf #159 SUCCESS; Tag und Produktquelle wurden nicht verschoben und das Produkt wurde nicht neu gebaut. Exact-source START **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/Integrität PASS. r8 ist ein verhaltensneutraler Schritt für Issue #290; UI, DB/Schema, Plan/Ist, Berechnungen/Berichte, Storage/Backup, offizielle Formulare und Benutzerdaten sind unverändert. Issues #164/#290/#556 bleiben OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Verwenden Sie den einzigen Top-Level-Einstieg **Personal**. Darin wechseln Sie zwischen **Register / Planung / Zeiterfassung / Berichte**. Der bestehende Fahrerplan bleibt über **Personal → Planung** erreichbar. Legacy/Core/Service-Routen bleiben intern aus Kompatibilitätsgründen erhalten; Personaldaten, Plan/Ist-Regeln und Berechnungen ändern sich nicht.


## P-5-Berichts-UX seit 10.28-r5 (auch in r6 aktuell)

Unter Personal → Berichte Format **PDF — zum Drucken** oder **Excel — zur Bearbeitung** wählen und einmal **Speichern…** verwenden. **Letzte Datei öffnen** folgt dem gewählten Format. P-5-Daten, Plan/Ist-Regeln und Berichtsinhalte bleiben unverändert.

## Mitarbeiter
Mitarbeiter einmal anlegen. Stammdaten und Spezialrollen sind getrennt; Rollen besitzen Datumsbereiche und erhalten die Historie. Mehrere Rollen sind möglich, wenn Zeitintervalle nicht kollidieren.

## Registerdaten
Unterstützte offizielle XLSX-Dateien werden automatisch erkannt und vor Anwendung angezeigt. Modi: nur abgleichen, leere Felder ergänzen oder konfliktfreie Änderungen übernehmen. Leere externe Werte löschen lokale Daten nicht.

## Dokumente
„Erforderlich“ und „Frist überwachen“ sind unabhängig. Verwaltete Kopien liegen in `Data/EmployeeDocuments`. Das Archivieren einer alten Version hebt die Anforderung nicht auf.

## Planung
Monatsplan unterstützt u. a. Mo–Fr, 2/2, 3/3, täglich und gewählte Wochentage. Detailplanung unterstützt Rollen, genaue Zeiten, D+, Orte und eigene Zyklen. Ist-Daten/Abwesenheiten werden nicht still überschrieben.

Fahrer-Routenplanung bleibt spezialisiert und getrennt. Mitarbeiter-PDF/Excel enthält nur explizit ausgewählte Personen.

## Arbeitszeitmodelle/Abwesenheiten
Normen sind nicht pauschal acht Stunden. Abwesenheiten haben im Zeitblatt Vorrang, ohne historischen Plan zu löschen.

## P-5/Bilanzen
Plan und Ist bleiben unterscheidbar. Bei Plan ohne Ist entscheidet der Nutzer ausdrücklich über eine mögliche Planübernahme in den Bericht.

## Stable 10.29-r8 — Aktualisierung

- Stable/Latest ist **v10.29-r8**, exakte Produktquelle `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, mit 8 kanonischen Assets.
- Direkte Zugänge **Zeiterfassung / Dienstpläne / Berichte** sind wiederhergestellt; **Mitarbeiter → Register / Planung / Zeiterfassung / Berichte** bleibt als zusätzlicher Weg verfügbar.
- Die Stable-Asset-Dateinamen auf GitHub verwenden das saubere Format `Taxo_v10_29_r8_...`, die veröffentlichten **Portable-ZIPs** erzeugen nach dem Entpacken jedoch weiterhin einen obersten Ordner mit `candidate_r8` im Namen. Dies ist ein bekanntes Verpackungsproblem von 10.29-r8, das beim finalen Release-Readiness-Audit gefunden wurde; `Taxo.exe` / `Taxo.app` melden weiterhin Version 10.29-r8.
- Workspace-Daten bleiben außerhalb des Releases. Vor dem Update Backup erstellen; 10.29-r8 benötigt keine Datenmigration.
