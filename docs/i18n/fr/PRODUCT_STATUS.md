# État du produit Taxo

**Stable / Latest :** 10.27-r4, source produit exacte `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets canoniques inchangés, prerelease=false, GitHub Latest. START 1876/1876, Windows/Win7/macOS et Defender/intégrité PASS ; publisher de promotion #47096686322 réussi. **Current Test :** aucune prerelease séparée plus récente. Stable précédente / rollback : v10.27-r1.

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
