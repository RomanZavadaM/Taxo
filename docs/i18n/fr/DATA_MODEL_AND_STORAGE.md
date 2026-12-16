# Modèle de données et stockage

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Le chemin du dernier rapport reste disponible tant que la fenêtre est ouverte. Sa réouverture ne crée aucune entrée dans le catalogue. Enregistrez le fichier dans un dossier sauvegardé. Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

Taxo sépare code et données utilisateur. Les enregistrements métier sont dans les bases du workspace ; les copies de fichiers sont dans des sous-répertoires gérés et liées par des IDs Taxo stables.

Domaines : entreprise/configuration ; employés, rôles, documents, plannings, absences et faits ; conducteurs, itinéraires, feuilles de route et odomètre ; véhicules, documents et TCC ; ordres ; correspondance ; briefings/stages ; événements/demandes STOIR ; tachygraphe.

Documents employés/véhicules, PaperDocuments/DocumentVault, pièces jointes, scans et fichiers STOIR restent la propriété de leurs modules. Le catalogue commun référence sans dupliquer les octets. Les fichiers générés dans Output ne deviennent pas automatiquement sources.

Une copie complète inclut bases et familles gérées et vérifie l’intégrité à la restauration. Le choix de langue est un réglage ; les valeurs canoniques restent ukrainiennes et un choix traduit est remappé avant persistance.
