# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.26-r7](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r7), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `b411ba4e982a97fa2892e8b9dfcef7785959cb05`. Les contrôles exact-source finaux START, Windows, Windows 7 et macOS Intel/ARM, ainsi que Defender/intégrité Windows/Win7, ont réussi ; le publisher #46474095549 a réussi.

**Stable / Latest reste v10.26-r4.** Utilisez r7 pour tester le catalogue unifié et la source des scans de tachygraphe ; les liens Stable restent volontairement sur r4.

## Nouveautés de r7

r7 ajoute les **scans de tachygraphe** comme source en lecture seule du catalogue unifié. Les octets restent dans `Data/TachographScans`, les métadonnées restent la propriété de la base tachygraphe et l'identité stable est `discs.id`. « Ouvrir la sélection » ouvre le scan existant ; **« Aller à la source »** ouvre l'onglet Tachygraphe et sélectionne l'enregistrement exact sans lancer la reconnaissance automatique ni modifier les intervalles/l'état. « Mes dossiers » ne conserve que la clé logique `tachograph_scan:<id>`.

Le modèle de sauvegarde ne change pas : la base tachygraphe est sauvegardée comme auparavant et les scans sont inclus lorsque l'option correspondante de la sauvegarde complète est activée. Les briefings/instructions et résultats préparés des modèles ne sont pas dupliqués car ils passent déjà par PaperDocuments/DocumentVault. STOIR n'a pas d'arborescence de fichiers propre ; les fichiers de feuilles de route sont différés jusqu'à preuve d'une relation persistante exacte fichier↔enregistrement.

OCR/IA reste ANALYZE → PROPOSE → REVIEW avant un APPLY explicite. Aucun APPLY automatique, fusion automatique des doublons ou réorganisation physique des fichiers.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
