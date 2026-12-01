# Modèle de données et stockage

Taxo sépare code et données utilisateur. Les enregistrements métier sont dans les bases du workspace ; les copies de fichiers sont dans des sous-répertoires gérés et liées par des IDs Taxo stables.

Domaines : entreprise/configuration ; employés, rôles, documents, plannings, absences et faits ; conducteurs, itinéraires, feuilles de route et odomètre ; véhicules, documents et TCC ; ordres ; correspondance ; briefings/stages ; événements/demandes STOIR ; tachygraphe.

Documents employés/véhicules, PaperDocuments/DocumentVault, pièces jointes, scans et fichiers STOIR restent la propriété de leurs modules. Le catalogue commun référence sans dupliquer les octets. Les fichiers générés dans Output ne deviennent pas automatiquement sources.

Une copie complète inclut bases et familles gérées et vérifie l’intégrité à la restauration. Le choix de langue est un réglage ; les valeurs canoniques restent ukrainiennes et un choix traduit est remappé avant persistance.
