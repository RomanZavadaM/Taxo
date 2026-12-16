# Stockage des documents et classification IA

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Le chemin du dernier rapport reste disponible tant que la fenêtre est ouverte. Sa réouverture ne crée aucune entrée dans le catalogue. Enregistrez le fichier dans un dossier sauvegardé. Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

Taxo utilise un catalogue logique au-dessus de plusieurs stockages propriétaires ; il ne déplace pas tous les fichiers dans un dossier ou une base unique.

Sources actuelles : PaperDocuments/DocumentVault, ordres, correspondance, documents employés, documents véhicules, scans tachygraphe et documents STOIR d’événements/demandes. Les IDs stables identifient les enregistrements.

**Ouvrir la sélection** ouvre le fichier vérifié. **Aller à la source** ouvre le module et l’enregistrement exacts. « Mes dossiers » conserve des références, pas des copies.

Les copies gérées conservent les informations utiles d’origine, taille et SHA-256. Un chemin non vide ne prouve pas l’existence des octets. L’archivage ne supprime pas silencieusement une copie.

Workflow IA/OCR autorisé : ANALYZE → PROPOSE → REVIEW → APPLY explicite. APPLY automatique, fusion silencieuse, écrasement et tri physique automatique sont désactivés.

La sauvegarde complète inclut toutes les familles gérées et vérifie les fichiers.
