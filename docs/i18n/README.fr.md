# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.26-r10](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r10), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `8fd14f9a1fea053176e7d71422e79eb95cea7b90`. START exact-source a réussi 1835/1835 ; Windows, Windows 7 et macOS Intel/ARM, ainsi que Defender/intégrité Windows/Win7, ont réussi ; le publisher #46639423269 a réussi.

**Stable / Latest reste v10.26-r4.** r10 est le premier slice d’architecture sans changement de comportement de l’Issue #290 ; les liens Stable restent volontairement sur r4.

## Nouveautés de r10

r10 n’ajoute aucune nouvelle logique métier. Le bloc odomètre/kilométrage de la feuille de route est déplacé du `main.py` monolithique vers `src/taxo/waybill_odometer.py`.

- `main.py` : 15 738 → 15 617 lignes ;
- le module prend en charge parsing odomètre/distance planifiée, prévision/affichage, avertissements de cohérence et lecture/écriture des valeurs ;
- les noms `main.<function>` existants restent disponibles via des imports de compatibilité ;
- le nouveau module ne dépend ni de Tk ni de `main` ;
- un regression guard verrouille l’ownership et un budget de non-croissance après extraction ;
- schéma, plan/fact, fichiers utilisateur, sauvegardes et Stable ne changent pas.

Issue #289 est fermé comme terminé après un nouvel inventaire post-r9. Les fichiers générés dans `Output` ne deviennent toujours pas des sources du catalogue par leur seule existence. OCR/IA reste ANALYZE → PROPOSE → REVIEW avant un APPLY explicite.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
