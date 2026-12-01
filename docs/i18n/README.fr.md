# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.26-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r9), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `c2e3b26c0c7a172ce697886930f8a5135eebe722`. START exact-source a réussi 1831/1831 ; Windows, Windows 7 et macOS Intel/ARM, ainsi que Defender/intégrité Windows/Win7, ont réussi ; le publisher #46610755341 a réussi.

**Stable / Latest reste v10.26-r4.** Utilisez r9 pour tester les vraies photos/pièces jointes liées aux demandes STOIR exactes de panne/réparation ; les liens Stable restent sur r4.

## Nouveautés de r9

r9 ajoute un domaine source-owned pour les fichiers d’une demande exacte : photo de panne/dommage, acte/liste de défauts, diagnostic/conclusion, devis/facture ou autre document. Les octets sont stockés sous `Data/STOIRDocuments/request_<request_id>` ; les métadonnées et IDs stables restent dans la table existante `vehicle_repair_request_documents`. Les originaux sont copiés, non déplacés/supprimés.

Le catalogue ajoute la source read-only `stoir_request_document`. « Ouvrir la sélection » ouvre le fichier vérifié ; **« Aller à la source »** ouvre le véhicule et la demande exacts. « Mes dossiers » ne conserve que `stoir_request_document:<id>`. Backup/restore inclut et valide ces fichiers.

r9 poursuit la modularisation : stockage dans `stoir_request_documents.py`, dialogues de documents STOIR dans `stoir_documents_ui.py`, connexion de fonctionnalité séparée. `main.py` n’a changé que de version et le grand UI de maintenance a diminué.

Les fichiers générés dans `Output` ne deviennent toujours pas des sources du catalogue par leur seule existence. OCR/IA reste ANALYZE → PROPOSE → REVIEW avant un APPLY explicite.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
