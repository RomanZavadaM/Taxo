# État du produit Taxo

**Stable / Latest :** 10.27-r1. **Current Test :** 10.27-r4, source produit exacte `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets canoniques, prerelease=true ; publisher #47074674630 réussi. La protection r4 de l’Issue #553 est intégrée ; l’acceptation manuelle du propriétaire reste requise.

Taxo couvre personnel/conducteurs, plan/réel du temps, itinéraires et feuilles de route, ordres, correspondance, briefings/stages, véhicules et documents, STOIR, tachygraphe analogique, rapports, stockage documentaire et backup/restore.

Le catalogue unifié présente les fichiers appartenant à leurs modules sans créer une deuxième base physique. OCR/IA suit ANALYZE → PROPOSE → REVIEW → APPLY explicite ; pas d’APPLY automatique, fusion silencieuse ni réorganisation physique.

Les affectations TCC sont many-to-many et restent séparées de l’affectation opérationnelle conducteur↔véhicule.

## 10.27-r4 — protection de modification des participants
- avant d’enregistrer rôle/note, Taxo revérifie l’ordre actif ;
- une ancienne boîte de modification ne peut pas écrire dans l’ordre précédent après changement de sélection ;
- la couverture existante ajout/recherche/modification/suppression/réouverture/preview/DOCX/PDF/JPG/backup→restore reste en place ;
- aucun changement DB/schéma, plan/réel, stockage ou snapshot figé des participants ;
- Stable reste 10.27-r1.

## 10.27-r3
- release exact : `v10.27-r3`, START 1875/1875 + Windows/Win7/macOS + Defender/intégrité PASS ;
- Stable reste 10.27-r1 jusqu’à approbation explicite du propriétaire.
- UI : uk/en/de/es/fr/ko/ja/zh-CN ;
- sélecteur persistant, actif après redémarrage ;
- mapping display↔canonical pour les choix persistés ;
- installateurs Windows/Windows 7 dans les huit langues ;
- documentation actuelle dans toutes les langues ;
- Stable reste 10.27-r1 jusqu’à approbation explicite.
