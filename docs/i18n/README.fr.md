# Taxo / Driver Worktime

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec les mêmes 8 assets canoniques. START **1949/1949 PASS** ; Windows/Windows 7/macOS Intel+ARM SUCCESS ; Defender/intégrité PASS. Le publisher Test #47823128673 et le publisher de promotion Stable #47826029577 ont réussi ; la promotion a réutilisé le même tag, la même source et les mêmes assets sans rebuild ni déplacement du tag. Stable précédent / rollback : **v10.28-r3**. r1 rétablit les accès directs **Feuille de temps / Plannings / Rapports** tout en conservant **Employés → Registre / Planification / Feuille de temps / Rapports** comme chemin supplémentaire. DB/schéma, plan/fact, storage/backup et formulaires officiels restent inchangés. Issues #164/#556 restent OPEN pour une validation UX/manuelle plus large.
<!-- TAXO_RELEASE_STATE_END -->

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

## État actuel

**Stable / Latest :** [Taxo 10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3), source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets inchangés, prerelease=false, GitHub Latest ; promotion #47406626938 SUCCESS.

**Current Test :** [Taxo v10.28-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r9), source produit exacte `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true ; START 1938/1938, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité PASS ; publisher #47690626094 SUCCESS. Stable/Latest reste v10.28-r3.

**Stable précédent / rollback :** v10.27-r4 reste immuable.

## Changements de 10.28-r6

10.28-r6 est une tranche UX limitée de l’Issue #164. Le bloc personnel n’a plus qu’une seule entrée visible de niveau supérieur, **Personnel**, avec la navigation interne **Registre / Planification / Feuille de temps / Rapports**. Le planning des conducteurs existant reste accessible via **Personnel → Planification**. Les routes legacy/core/service sont conservées en interne pour compatibilité. DB/schéma, plan/fact, calculs du temps de travail, storage/backup, contenu des rapports, helpers de nom et formulaires officiels restent inchangés. L’Issue #164 reste ouverte pour la séparation ultérieure Simple/Avancé et l’acceptation UI manuelle.

## Changements de 10.28-r3

10.28-r3 est une tranche d’architecture Issue #290 sans changement de comportement. `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` et `route_schedule_to_text` ont été déplacés ensemble de `main.py` vers le module pur `src/taxo/route_schedule.py`, sans dupliquer la logique temporelle. Les anciens noms `main.<name>` restent disponibles par import/re-export. `main.py` passe de 15 580 à 15 473 lignes. UI/comportement métier, DB/schéma, plan/réel, stockage/sauvegarde, données utilisateur et formulaires ukrainiens officiels restent inchangés.

## Changements de 10.28-r2

Lors de l’export d’un DOCX préparé, le nom proposé n’expose plus les 8 derniers caractères du `snapshot_id` interne. Nouveau format : `<titre>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` ; pour une date ancienne ou invalide, `дата-невідома` est utilisé. Les deux écrans d’export utilisent les valeurs vérifiées `created_at` et `edit_revision`. Snapshot/provenance, store/index/catalogue, DB/schéma et contenu DOCX restent inchangés.
## Changements de 10.27-r10

Dans **Documents → créer une copie DOCX modifiable**, Taxo ne propose plus `_edit` ni `Taxo_document_edit.docx`. Source connue : `<nom-original>_копія-для-редагування.docx`; fallback : `Підготовлений_документ_копія-для-редагування.docx`. Le contenu DOCX, le snapshot, le catalogue/stockage, la DB/le schéma et plan/réel restent inchangés.

## Changements de 10.27-r9

Dans **Personnel → Planning de travail simple**, le nom PDF/XLSX proposé pour un seul employé sans nom n’utilise plus le marqueur technique `ID-...`. Si un matricule existe, Taxo utilise `працівник-<matricule>`; si le nom et le matricule sont tous deux absents, il utilise `працівник-<Taxo-ID>`. Les noms pour les employés nommés et les sélections multiples restent inchangés. Les données du planning, le contenu PDF/XLSX, la DB/le schéma, plan/réel, stockage/sauvegarde et les formulaires ukrainiens officiels ne changent pas.

## Changements de r8

Dans **Contrôle №340 / bilan d’un conducteur**, le nom PDF proposé correspond désormais au nom de la fonction et au standard UX commun : `Контроль_340_YYYY-MM_<nom>.pdf` au lieu de `Аналіз_340_<nom>_YYYY_MM.pdf`. Les calculs, le contenu PDF, la sélection conducteur/mois, DB/schéma, plan/réel, stockage/sauvegarde et les formulaires ukrainiens officiels restent inchangés. L’Issue #164 reste ouverte pour la ligne UX/noms de rapports plus large.

## Changements de r7

Dans **Documents des véhicules → Rapport d’état**, le nom PDF/XLSX proposé contient désormais la date, le périmètre des véhicules (en service/tous) et le périmètre des états (problèmes/tous). Les quatre combinaisons de filtres ont donc des noms lisibles distincts et ne risquent plus de s’écraser. Le contenu/les filtres du rapport, DB/schéma, règles métier, stockage/sauvegarde et formulaires officiels ukrainiens restent inchangés. L’Issue #164 reste ouverte pour la ligne UX/noms de rapports plus large.

## Changements de r6

Dans **Ordres → Participants / Véhicules**, l’aide de sélection et l’identité de la boîte de modification adaptent maintenant le retour à la ligne à la largeur réelle du conteneur. La régression Tk vérifie le sélecteur à 760×520 et la boîte de modification à 520×240, avec les actions principales toujours accessibles. Il s’agit uniquement d’un changement d’interface : DB/schéma, logique métier, stockage et formulaires officiels ukrainiens restent inchangés. L’Issue #556 reste ouverte pour l’acceptation manuelle DPI/navigation plus large.

## Changements de r5

Dans **Personnel → Rapports → Tableau P-5**, les noms de fichiers distinguent désormais les deux sélections : `Табель_П5_YYYY-MM_активні-працівники.*` et `Табель_П5_YYYY-MM_усі-працівники.*`. Seul le nom de fichier proposé change ; le contenu P-5, plan/réel, base de données, stockage et sauvegarde restent inchangés. L’Issue #164 reste ouverte pour la ligne UX plus large.

## Changements de r4

r4 renforce **Ordres → Participants / Véhicules**. Avant d’enregistrer un rôle ou une note, Taxo vérifie de nouveau l’ordre actif. Si la sélection du registre a changé pendant que la boîte de modification restait ouverte, l’ancienne boîte refuse l’écriture, conserve la ligne d’origine et demande de rouvrir la modification. La régression existante couvre déjà ajout/recherche/modification/suppression/réouverture/preview/DOCX/PDF/JPG et backup→restore. L’Issue #553 est fermée comme terminée après l’acceptation explicite du propriétaire et la promotion en Stable.

## Changements de r2

r2 conserve le comportement : `parse_attestation_period` et `format_attestation_period` ont été déplacés de `main.py` vers `src/taxo/attestation_period.py`. `main.py` passe de 15 597 à 15 579 lignes. Le parser d’itinéraire n’a pas été déplacé et la logique partagée `time_to_minutes` n’a pas été dupliquée.

## Changements de r1

r1 effectue une extraction sans changement de comportement : `waybill_date_range_label` et `waybill_time_label` ont été déplacés de `main.py` vers `src/taxo/waybill_datetime.py`. `main.py` passe de 15 617 à 15 597 lignes. Les anciens noms `main.<function>` restent disponibles via import/re-export.

r1 ne modifie ni le schéma de base, ni plan/réel, ni le stockage, ni les données utilisateur. L’extraction r10 précédente du kilométrage/compteur reste dans `src/taxo/waybill_odometer.py` ; le catalogue documentaire et les fonctions source-owned restent inchangés.

## Langues

Taxo 10.27-r4 propose l’interface de l’application en **ukrainien, anglais, allemand, espagnol, français, coréen, japonais et chinois simplifié**. Le sélecteur de langue se trouve dans le menu de l’application ; le choix est enregistré et prend effet après le redémarrage de Taxo.

L’ukrainien reste la langue canonique des valeurs métier enregistrées. La localisation concerne uniquement l’affichage : elle ne réécrit pas les valeurs SQLite, les données plan/réel ni les fichiers utilisateur. Les installateurs Windows et Windows 7 prennent en charge les mêmes huit langues. La documentation utilisateur et administrateur actuelle est maintenue dans toutes les langues du projet.

## Téléchargement — Stable 10.28-r3

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/Taxo_v10_28_candidate_r3_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/SHA256SUMS_v10_28_r3.txt) · [Release complet](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3)

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

[Documentation française](fr/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).
