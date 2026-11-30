# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4), 8 fichiers canoniques, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=false, GitHub Latest.

**Current Test :** [Taxo 10.26-r6](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r6), prerelease=true, 8 fichiers canoniques, cible immuable exacte produit/tag `f1ff1428b350f4b6d6879f94c94cfe1375531f63`. Les contrôles finaux exact-source Windows, Windows 7 et macOS Intel/ARM ainsi que Defender/intégrité Windows/Win7 ont réussi ; le publisher #46443441180 a réussi.

**Stable / Latest reste v10.26-r4.** Utilisez r6 pour tester le catalogue unifié et la navigation exacte vers l’enregistrement source ; les liens de téléchargement Stable restent volontairement sur r4.

## Nouveautés de r6

Le catalogue unifié « Documents » indexe maintenant en lecture seule trois sources existantes sans déplacer ni dupliquer les fichiers :

- la correspondance et ses pièces jointes gérées vérifiées ;
- les documents des employés depuis `employee_documents` ;
- les documents des véhicules depuis `vehicle_documents`.

Les modules sources restent propriétaires des fichiers et métadonnées. Les liens utilisent des ID Taxo stables plutôt que des rapprochements par nom. r6 ajoute une action séparée **« Aller à la source »** : la correspondance ouvre la lettre exacte, un document d’employé ouvre l’enregistrement exact (y compris archivé si nécessaire) et un document de véhicule ouvre le véhicule et l’enregistrement de document exacts. Les copies gérées des véhicules sont vérifiées par taille/SHA256, les pièces jointes de correspondance utilisent leur contrôle d’intégrité existant et « Mes dossiers » ne stocke qu’une appartenance logique. r6 n’active ni OCR/AI APPLY, ni fusion automatique des doublons, ni réorganisation physique des fichiers.

Stable r4 conserve aussi le modèle TCC flexible : une personne peut être affectée à plusieurs véhicules ; un véhicule peut avoir 0, 1 ou plusieurs personnes TCC ; un véhicule sans personne reste dans le relevé et s’exporte avec le champ personne vide.

## État des langues

L’**interface de Taxo est actuellement en ukrainien**. Il n’existe pas de sélecteur de langue de l’interface à l’exécution. L’installateur Windows prend en charge l’ukrainien et l’anglais. Cette page est une traduction française de la documentation/README, pas une interface française de l’application.

## Téléchargement — Stable 10.26-r4

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/Taxo_v10_26_candidate_r4_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r4/SHA256SUMS_v10_26_r4.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
