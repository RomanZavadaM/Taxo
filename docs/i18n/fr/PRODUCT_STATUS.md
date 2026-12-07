# Taxo — état du produit

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec les mêmes 8 assets canoniques. START **1949/1949 PASS** ; Windows/Windows 7/macOS Intel+ARM SUCCESS ; Defender/intégrité PASS. Le publisher Test #47823128673 et le publisher de promotion Stable #47826029577 ont réussi ; la promotion a réutilisé le même tag, la même source et les mêmes assets sans rebuild ni déplacement du tag. Stable précédent / rollback : **v10.28-r3**. r1 rétablit les accès directs **Feuille de temps / Plannings / Rapports** tout en conservant **Employés → Registre / Planification / Feuille de temps / Rapports** comme chemin supplémentaire. DB/schéma, plan/fact, storage/backup et formulaires officiels restent inchangés. Issues #164/#556 restent OPEN pour une validation UX/manuelle plus large.

> **Assets Stable :** après la maintenance du release, les fichiers publiés de 10.29-r1 utilisent des noms propres sans `candidate` ; version/tag/source exacte restent inchangés, les 7 assets ZIP/EXE n’ont pas été reconstruits et ont conservé ID/SHA-256 ; le manifeste checksum a été actualisé pour les nouveaux noms.
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — architecture des segments de travail
- 12 helpers purs de normalisation/intégrité ont été déplacés de `main.py` vers `src/taxo/worklog_segments.py`.
- Les accès historiques `main.<name>` / `core.<name>` restent disponibles via import/re-export.
- `main.py` : 15 414 → 15 172 lignes.
- Aucun changement de UI, DB/schéma, plan/fact, storage/backup, données utilisateur ou formulaires officiels.
- Issue #290 reste OPEN.

## 10.28-r5 — UX des rapports et terminologie
- P-5 : un sélecteur de format + une action **Enregistrer…** + une action **Ouvrir le dernier**.
- État des documents véhicule : sélecteur de format + une action **Enregistrer…**.
- Rapports de temps de la personne sélectionnée et legacy : sélecteur + une action **Enregistrer…**.
- Le libellé Contrôle №340 est harmonisé dans les dialogues.
- Contenu/calculs, DB/schéma, plan/fact, storage/backup, helpers de nom et routes de navigation restent inchangés.
- Stable/Latest reste v10.28-r3 ; r5 est Current Test.

**Stable / Latest :** **10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets inchangés, prerelease=false, GitHub Latest ; promotion Stable #47826029577 SUCCESS. **Stable précédent / rollback :** 10.28-r3.

## 10.28-r4 — architecture des durées
- Sept helpers de durée ont été déplacés de `main.py` vers `src/taxo/duration_values.py`.
- L’accès historique `main.<name>` reste disponible par import/re-export.
- `main.py` : 15 473 → **15 414** lignes.
- Aucun changement UI/métier, DB/schéma, plan/fact, storage/backup, données utilisateur ou sorties ukrainiennes officielles.
- Stable/Latest reste v10.28-r3 ; r4 est le Test précédent et r5 est Current Test.

## 10.28-r3 — architecture du planning de route
- `time_to_minutes`, `parse_hhmm`, `ROUTE_POINT_TYPES`, `parse_route_schedule_text` et `route_schedule_to_text` ont été déplacés ensemble vers `src/taxo/route_schedule.py` ;
- l’accès historique `main.<name>` reste disponible par import/re-export ;
- `main.py` : 15 580 → 15 473 lignes ; garde no-growth à 15 473 ;
- le nouveau module n’a pas de dépendance Tk et n’importe pas `main` ;
- UI/comportement métier, DB/schéma, plan/réel, stockage/sauvegarde, données utilisateur et formulaires ukrainiens officiels restent inchangés ;
- l’Issue #290 reste ouverte pour la modularisation plus large.

## 10.28-r2 — nom du PDF préparé
- aucun suffixe d’ID interne dans le nom proposé ;
- format : `<titre>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf` ;
- horodatage ancien/invalide : `дата-невідома` ;
- contenu PDF, provenance, catalogue/stockage/index, DB/schéma et plan/réel inchangés ;
- Issue #164 reste ouverte pour la ligne UX plus large.

## 10.28-r2 — nom du DOCX préparé
- le `snapshot_id` interne n’apparaît plus dans le nom proposé ;
- format : `<titre>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` ;
- date ancienne/invalide : `дата-невідома` ;
- les écrans d’export utilisent `created_at + edit_revision` vérifiés ;
- snapshot/provenance, store/index/catalogue, DB/schéma et contenu DOCX restent inchangés ;
- Issue #164 reste ouverte.
## 10.27-r10 — nom de la copie DOCX modifiable
- supprime `_edit` et `Taxo_document_edit.docx` visibles par l’utilisateur ;
- source connue : `<nom>_копія-для-редагування.docx` ;
- fallback : `Підготовлений_документ_копія-для-редагування.docx` ;
- contenu DOCX, snapshot, catalogue/stockage, DB/schéma et plan/réel restent inchangés ;
- Issue #164 reste ouverte.

## 10.27-r10 — fallback du nom du planning mensuel simple
- pour un seul employé sans nom, `ID-...` n’est plus proposé ;
- avec matricule : `працівник-<matricule>` ;
- sans nom ni matricule : `працівник-<Taxo-ID>` ;
- les employés nommés, les sélections multiples, les données, le contenu PDF/XLSX, la DB/le schéma, plan/réel et stockage/sauvegarde restent inchangés ;
- Issue #164 reste ouverte pour la ligne UX/noms de rapports plus large.

## 10.27-r8 — nom du Contrôle №340
- nom PDF proposé : `Контроль_340_YYYY-MM_<nom>.pdf` ;
- l’ancien `Аналіз_340_<nom>_YYYY_MM.pdf` n’est plus proposé ;
- calculs, contenu PDF, sélection conducteur/mois, DB/schéma, plan/réel, stockage/sauvegarde restent inchangés ;
- l’Issue #164 reste ouverte pour la ligne UX/noms de rapports plus large.

## 10.27-r7 — nom du rapport d’état des documents véhicule
- le nom contient la date du rapport, le périmètre des véhicules et le périmètre des états ;
- les quatre combinaisons actif/tous × problèmes/tous ont des noms PDF/XLSX distincts et lisibles ;
- contenu/filtres, DB/schéma/business/storage/backup restent inchangés ;
- l’Issue #164 reste ouverte pour la ligne UX/noms de rapports plus large.

## 10.27-r6 — participants dans les fenêtres étroites
- l’aide de sélection et l’identité d’édition adaptent le retour à la ligne à la largeur réelle ;
- la régression live Tk couvre le picker 760×520 et le dialogue 520×240 ;
- les actions principales restent visibles et dans les limites du dialogue ;
- DB/schéma/business/storage et formulaires officiels ukrainiens ne changent pas ;
- l’Issue #556 reste ouverte pour l’acceptation manuelle DPI/navigation plus large.

## 10.27-r5 — nom P-5 selon le périmètre
- actifs uniquement : `Табель_П5_YYYY-MM_активні-працівники.*` ;
- tous les employés : `Табель_П5_YYYY-MM_усі-працівники.*` ;
- seul le nom proposé change ; contenu P-5, plan/réel, DB/stockage/sauvegarde restent inchangés ;
- l’Issue #164 reste ouverte pour la ligne UX plus large.

## 10.27-r4 — protection de la modification des participants
- avant d’enregistrer rôle/note, Taxo vérifie de nouveau l’ordre actif ;
- une ancienne boîte de modification ne peut pas écrire dans l’ordre précédent après un changement de sélection du registre ;
- la couverture ajout/recherche/modification/suppression/réouverture/preview/DOCX/PDF/JPG/backup→restore reste en place ;
- aucune modification DB/schéma, plan/réel, stockage ou snapshot figé des participants ;
- l’Issue #553 est fermée comme terminée après l’acceptation explicite du propriétaire.

Taxo couvre personnel/conducteurs, plan/réel du temps, itinéraires et feuilles de route, ordres, correspondance, briefings/stages, véhicules et documents, STOIR, tachygraphe analogique, rapports, stockage documentaire et backup/restore.

Le catalogue unifié présente les fichiers appartenant à leurs modules sans créer une deuxième base physique. OCR/IA suit ANALYZE → PROPOSE → REVIEW → APPLY explicite.

## Localisation
L’interface runtime et les installateurs Windows/Windows 7 prennent en charge uk/en/de/es/fr/ko/ja/zh-CN. La localisation ne concerne que l’affichage : elle ne réécrit pas silencieusement les valeurs métier canoniques persistées, les données utilisateur libres ni les documents de sortie officiels ukrainiens.
