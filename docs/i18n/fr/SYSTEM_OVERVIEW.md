# Vue d’ensemble de Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r7**, source exacte `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets ; START 1929/1929, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47552575001 SUCCESS. r7 aligne le menu **« Sections »** sur la navigation du personnel : une seule route canonique **« Personnel »** → Registre reste dans la navigation ordinaire ; les entrées en double **« Feuille de temps »** et **« Planning des conducteurs »** sont retirées uniquement de ce menu, tandis que les routes legacy/core/service et les fonctions restent disponibles via Personnel/compatibilité. DB/schéma, plan/fact, calculs, storage/backup, contenu des rapports, helpers de nom et formulaires officiels sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — enregistrement unifié des rapports

Pour P-5, **État des documents des véhicules** et les rapports de temps, choisissez d’abord **PDF — pour impression** ou **Excel — pour modification**, puis utilisez une seule action **Enregistrer…**. Dans P-5, **Ouvrir le dernier** ouvre le dernier fichier du format choisi. Les boîtes de dialogue utilisent désormais uniformément « Contrôle №340 ». Le contenu et les calculs des rapports restent inchangés.

Taxo est un système de bureau pour une entreprise de transport. Il regroupe personnel, véhicules, plannings, temps de travail, feuilles de route, ordres, correspondance, briefings, documents, maintenance, tachygraphe, rapports et sauvegardes dans un espace de travail.

## Modules principaux
1. **Personnel** — fiches, rôles datés, documents, contrôle des échéances, planning, feuilles de temps et rapports.
2. **Conducteurs et temps** — plan/réel, services fractionnés, conduite/travail/repos, registre 60 jours et attestations d’activités.
3. **Véhicules** — fiches, odomètre, documents, copies gérées, contrôle local et affectations TCC.
4. **Exploitation** — itinéraires, feuilles de route, paires conducteur–véhicule explicites, ordres et participants.
5. **Documents** — modèles, DOCX/PDF préparés, révisions, signature papier, scans optionnels, dossiers logiques et catalogue unifié read-only.
6. **Correspondance** — entrants/sortants, numérotation, pièces jointes, faits d’envoi/réception, délais, dossiers et chaînes.
7. **Briefings et stages** — programmes, planning, listes, documents et preuve de réalisation séparée.
8. **STOIR** — maintenance/réparation, demandes et fichiers gérés.
9. **Tachygraphe** — disques analogiques, candidats reconnus, vérification manuelle et rapports.
10. **Sauvegarde** — sauvegarde légère et migration/restauration complète.

## Stockage
Programme et données sont séparés. Le workspace contient SQLite, copies gérées, scans, Output, sauvegardes, archives et logs.

## Localisation
10.27-r3 ajoute une interface display-only pour uk/en/de/es/fr/ko/ja/zh-CN. L’ukrainien reste canonique pour les valeurs persistées. Les formulaires officiels ukrainiens ne sont pas traduits silencieusement.

## Limite de sécurité
Les suggestions automatiques et la reconnaissance nécessitent une vérification humaine. Données de registre, données opérationnelles locales et copies stockées conservent des propriétaires distincts.

## Stable 10.28-r3 — limite d’architecture
Les helpers de planification de route/temps appartiennent désormais à `src/taxo/route_schedule.py` ; l’accès historique `main.<name>` reste disponible par import/re-export. Les noms proposés DOCX/PDF de r1/r2 sont lisibles et n’exposent plus d’ID internes. DB/schéma, plan/fact, workspace/stockage, données utilisateur et formulaires ukrainiens officiels restent inchangés.


## Historical Test 10.28-r4 — limite d’architecture
Les conversions de durée appartiennent maintenant à `src/taxo/duration_values.py` ; l’accès historique `main.<name>` est conservé. `main.py` compte 15 414 lignes. Le comportement UI/métier et les contrats de données/stockage sont inchangés.
