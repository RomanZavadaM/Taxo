# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.27-r1](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.27-r1), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `2aed24532792c5c94a6a235ab69961891f1e30da`. START exact-source a réussi 1839/1839 ; Windows, Windows 7 et macOS Intel/ARM, ainsi que Defender/intégrité Windows/Win7, ont réussi ; le publisher #46648148140 a réussi.

**Stable / Latest reste v10.26-r4.** r1 est le deuxième slice Test consacré uniquement à l’architecture dans l’Issue #290 ; les liens Stable restent volontairement sur r4.

## Changements de r1

r1 effectue une extraction sans changement de comportement : `waybill_date_range_label` et `waybill_time_label` ont été déplacés de `main.py` vers `src/taxo/waybill_datetime.py`. `main.py` passe de 15 617 à 15 597 lignes. Les anciens noms `main.<function>` restent disponibles via import/re-export.

r1 ne modifie ni le schéma de base, ni plan/réel, ni le stockage, ni les données utilisateur. L’extraction r10 précédente du kilométrage/compteur reste dans `src/taxo/waybill_odometer.py` ; le catalogue documentaire et les fonctions source-owned restent inchangés.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
