# Stockage des documents et classification IA

Taxo utilise un catalogue logique au-dessus de plusieurs stockages propriétaires ; il ne déplace pas tous les fichiers dans un dossier ou une base unique.

Sources actuelles : PaperDocuments/DocumentVault, ordres, correspondance, documents employés, documents véhicules, scans tachygraphe et documents STOIR d’événements/demandes. Les IDs stables identifient les enregistrements.

**Ouvrir la sélection** ouvre le fichier vérifié. **Aller à la source** ouvre le module et l’enregistrement exacts. « Mes dossiers » conserve des références, pas des copies.

Les copies gérées conservent les informations utiles d’origine, taille et SHA-256. Un chemin non vide ne prouve pas l’existence des octets. L’archivage ne supprime pas silencieusement une copie.

Workflow IA/OCR autorisé : ANALYZE → PROPOSE → REVIEW → APPLY explicite. APPLY automatique, fusion silencieuse, écrasement et tri physique automatique sont désactivés.

La sauvegarde complète inclut toutes les familles gérées et vérifie les fichiers.
