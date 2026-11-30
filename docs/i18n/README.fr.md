# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, maintenance, rapports et sauvegardes.

## Version actuelle

**Stable / Latest : [Taxo 10.26-r2](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).** 8 fichiers, source produit exacte `5bf46477780f86de5e5ad42276a29bfdee70ed10`, prerelease=false, GitHub Latest.

**Current Test : [Taxo 10.26-r4](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r4).** 8 fichiers, source produit exacte `956f7804a34218f7264561a3c1e07a7965965cf0`, prerelease=true. r4 rétablit l’affectation TCC flexible many-to-many : un employé peut être affecté à plusieurs véhicules ; un véhicule propre/au bilan peut avoir 0/1/plusieurs employés TCC et, sans employé, reste dans le relevé/PDF/XLSX avec les champs du travailleur vides. L’absence de travailleur ne bloque pas l’export. Issue #710 reste ouverte jusqu’à la validation manuelle. Test précédent / rollback : [Taxo 10.26-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r3).

10.26-r2 conserve l’affectation TCC employé↔véhicule séparée de l’affectation opérationnelle du conducteur. La période de validité et la note d’une affectation TCC existante peuvent maintenant être modifiées via **« Modifier… »** ou un double-clic sans suppression puis nouvel ajout ; les périodes qui se chevauchent restent bloquées.

## Téléchargements

Stable : [START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/Taxo_v10_26_candidate_r2_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.26-r2/SHA256SUMS_v10_26_r2.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.26-r2).

## Données et documentation

Conservez les bases et documents dans un dossier de travail séparé et sauvegardez-le avant une mise à jour. [Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md).

Le développement commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
