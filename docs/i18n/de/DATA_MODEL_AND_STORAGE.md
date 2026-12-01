# Datenmodell und Speicherung

## Grundsätze
Taxo trennt Programmcode und Arbeitsdaten. Geschäftsdaten liegen in Workspace-Datenbanken; verwaltete Dateien liegen in Workspace-Unterverzeichnissen und werden über stabile Taxo-IDs referenziert.

## Kerndaten
Unternehmens-/Programmeinstellungen; Mitarbeiter, Rollen, Dokumente, Pläne, Abwesenheiten und Ist-Zeiten; Fahrer, Routen, Fahrtenblätter und Kilometerstände; Fahrzeuge, Fahrzeugdokumente und TCC-Zuordnungen; Anordnungen, Beteiligte und vorbereitete Dokumente; Korrespondenz und Anhänge; Unterweisungen/Praktika; STOIR-Ereignisse/Anträge; Tachographdaten und Scans.

## Dateien
Mitarbeiter-/Fahrzeugdokumente, PaperDocuments/DocumentVault, Korrespondenzanhänge, Tachographscans und STOIR-Dateien bleiben im Speicher ihres jeweiligen Moduls. Der gemeinsame Katalog referenziert sie, dupliziert aber keine Bytes.

Generierte Output-Dateien werden nicht allein durch ihre Existenz zu einer Quelldateifamilie.

## Sicherung
Eine vollständige Workspace-Kopie umfasst Datenbanken und verwaltete Dateifamilien und prüft die Integrität beim Restore. Ein gespeicherter Pfad allein beweist nicht, dass die Datei existiert.

## Lokalisierung
Die Locale-Auswahl ist eine Einstellung. Geschäftswerte bleiben kanonisch Ukrainisch. Übersetzte Combobox-Anzeigen werden vor dem Speichern auf den kanonischen Wert zurückgeführt.
