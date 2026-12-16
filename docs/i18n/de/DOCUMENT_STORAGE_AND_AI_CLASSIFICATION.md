# Dokumentspeicherung und KI-Klassifizierung

<!-- TAXO_RELEASE_STATE_START -->
> **[Stabile Version 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Vorherige Version 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Der letzte Berichtspfad bleibt verfügbar, solange das Fenster geöffnet ist. Erneutes Öffnen erzeugt keinen Katalogeintrag. Speichern Sie den Bericht in einem gesicherten Ordner. Sichern Sie vor dem Update den Arbeitsordner. Das Datenbankschema bleibt gleich. Eine Migration ist nicht erforderlich.

Taxo legt einen logischen Katalog über mehrere quelleneigene Speicher. Es verschiebt nicht alle Dateien in einen einzigen physischen Ordner oder eine neue Dokumentdatenbank.

## Quellen
Aktuelle Familien: PaperDocuments/DocumentVault, Anordnungen, Korrespondenz, Mitarbeiterdokumente, Fahrzeugdokumente, Tachographscans, STOIR-Ereignisdokumente und Dokumente von Reparaturanträgen. Stabile Taxo-IDs identifizieren Datensätze.

**Auswahl öffnen** öffnet die verifizierte Datei. **Zur Quelle** öffnet das besitzende Modul und den exakten Datensatz. „Meine Ordner“ speichern Verweise, keine Dateikopien.

## Integrität
Verwaltete Kopien behalten relevante Herkunftsinformationen, Dateigröße und SHA-256. Ein nichtleerer Pfad ist kein Existenznachweis. Archivierung löscht keine verwalteten Bytes stillschweigend.

## KI/OCR
Zulässig ist: ANALYZE → PROPOSE → REVIEW → ausdrückliches APPLY. Automatisches APPLY, stilles Zusammenführen, stilles Überschreiben von Metadaten und automatisches physisches Umsortieren sind deaktiviert.

## Backup
Vollständige Sicherung/Wiederherstellung umfasst alle verwalteten Quellfamilien und prüft Dateien. Generated Output bleibt getrennt, solange ein Modul ihn nicht ausdrücklich als Quellendokument übernimmt.
