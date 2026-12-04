# État du produit Taxo

**Stable / Latest :** 10.27-r4, source exacte `10ee33ff66d8f79757ab40291ea7f709951421bb`, 8 assets, GitHub Latest. **Current Test :** 10.27-r7, source exacte `57a22e7a3456afb5763748b1daa9de6de986b0eb`, 8 assets, prerelease=true ; publisher #47354066832 SUCCESS.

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
