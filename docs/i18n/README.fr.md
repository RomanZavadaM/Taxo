# Taxo / Driver Worktime

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo est un système de bureau pour les entreprises de transport : personnel et véhicules, horaires et temps de travail, feuilles de route, ordres, documents, correspondance, maintenance, rapports, relevés TCC des véhicules et sauvegardes.

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

## Télécharger · 10.29-r9

[Windows x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows_x64_Portable.zip) · [Windows x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows_x64.exe) · [Windows 7 x64 Portable](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Windows7_x64_Portable.zip) · [Windows 7 x64 Setup](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_Setup_Windows7_x64.exe) · [macOS Apple Silicon](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_arm64_Portable.zip) · [macOS Intel](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_macOS_x86_64_Portable.zip) · [START](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/Taxo_v10_29_r9_START.zip) · [SHA-256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.29-r9/SHA256SUMS_v10_29_r9.txt)

Sous Windows, extrayez tout le ZIP portable dans un dossier distinct et lancez Taxo.exe. Windows 7 dispose de sa propre version. Sur Mac, choisissez arm64 pour Apple Silicon ou x86_64 pour Intel.

Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

## Taxo 10.29-r9

Dans le rapport des documents des véhicules, choisissez PDF ou Excel et enregistrez. « Ouvrir le dernier » rouvre le dernier fichier enregistré dans cette fenêtre. Un changement de format ou une annulation conserve cette référence.

Faites défiler l’aperçu de l’ordre. Les commandes de création, d’impression et de fermeture restent accessibles. Seuls les ordres modifiables proposent la commande de modification.

Lorsque vous fermez ou annulez un formulaire modifié concernant un itinéraire, un entretien, une réparation ou un intervalle du chronotachygraphe, choisissez Non pour poursuivre la saisie ou Oui pour abandonner les modifications.

## Langues

Taxo 10.27-r4 propose l’interface de l’application en **ukrainien, anglais, allemand, espagnol, français, coréen, japonais et chinois simplifié**. Le sélecteur de langue se trouve dans le menu de l’application ; le choix est enregistré et prend effet après le redémarrage de Taxo.

L’ukrainien reste la langue canonique des valeurs métier enregistrées. La localisation concerne uniquement l’affichage : elle ne réécrit pas les valeurs SQLite, les données plan/réel ni les fichiers utilisateur. Les installateurs Windows et Windows 7 prennent en charge les mêmes huit langues. La documentation utilisateur et administrateur actuelle est maintenue dans toutes les langues du projet.

## Données et documentation

Conservez les bases et documents dans un espace de travail séparé et sauvegardez-le avant une mise à jour. Les bases utilisateur, scans et documents personnels ne font pas partie du release.

[Guide utilisateur (ukrainien)](../guides/USER_MANUAL.md) · [Démarrage rapide (ukrainien)](../guides/QUICK_START.md) · [Historique des versions](../releases/RELEASE_INDEX.md)

Le développement/recovery commence par [START_HERE.md](../../START_HERE.md). Le README ukrainien et l’état GitHub réel font autorité.

[Documentation française](fr/README.md)

Copyright © 2026 Roman Zavada (Роман Завада). Tous droits réservés. [LICENSE](../../LICENSE.md).

<details>
<summary>Historique des versions</summary>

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

</details>
