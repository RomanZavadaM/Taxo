# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.26-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r8), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `a4e135f5a620b131d981649090dd31f7da731103`. START exact-source a réussi 1823/1823 ; Windows, Windows 7 et macOS Intel/ARM, ainsi que Defender/intégrité Windows/Win7, ont réussi ; le publisher #46495365505 a réussi.

**Stable / Latest reste v10.26-r4.** Utilisez r8 pour tester les vrais documents STOIR liés aux événements de maintenance/réparation dans le catalogue unifié ; les liens Stable restent volontairement sur r4.

## Nouveautés de r8

r8 ajoute un vrai domaine de fichiers, appartenant à STOIR, pour les fichiers qu’un utilisateur joint à un événement de maintenance/réparation déjà enregistré : acte, protocole/conclusion, facture/bon de livraison, photo des travaux/de l’état ou autre document STOIR. Les octets sont copiés dans `Data/STOIRDocuments` ; les métadonnées et l’ID stable restent dans la table `vehicle_maintenance_documents` de la base principale existante. Le fichier original sélectionné n’est ni déplacé ni supprimé.

Le catalogue unifié ajoute une seule source en lecture seule, `stoir_document`. « Ouvrir la sélection » ouvre le fichier stocké après contrôle d’intégrité ; **« Aller à la source »** ouvre STOIR sur le véhicule et l’événement exacts. « Mes dossiers » ne conserve que `stoir_document:<id>`. La sauvegarde/restauration complète du workspace inclut ces fichiers et vérifie taille/SHA-256.

Les fichiers générés dans `Output` — feuilles de route, formulaires de confirmation d’activité, rapports, plannings et autres sorties PDF/DOCX — ne deviennent pas des sources du catalogue simplement parce que Taxo les génère. Les protocoles OTK restent des documents véhicule ; les scans papier retournés restent dans DocumentVault ; les pièces jointes aux demandes de réparation ne font pas partie de ce slice r8.

OCR/IA reste ANALYZE → PROPOSE → REVIEW avant un APPLY explicite. Aucun APPLY automatique, fusion automatique des doublons ou réorganisation physique des fichiers source.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
