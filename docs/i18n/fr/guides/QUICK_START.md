# Démarrage rapide — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r5**, source exacte `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets ; START 1918/1918, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47532974349 SUCCESS. r5 unifie les rapports : **choisir le format → une seule action « Enregistrer… »** pour P-5, l’état des documents véhicule et les rapports de temps ; P-5 a une seule action « Ouvrir le dernier » ; le libellé Contrôle №340 est harmonisé. Calculs, DB/schéma, plan/fact, storage/backup, helpers de nom et routes de navigation restent inchangés.
<!-- TAXO_RELEASE_STATE_END -->

Pour le travail normal, utilisez **Stable/Latest 10.28-r3**. Current Test est v10.28-r4 ; Stable/Latest reste v10.28-r3.

Windows propose Setup et Portable ; Windows 7 SP1 x64 utilise le paquet Windows7_x64. macOS propose arm64/x86_64. START.bat sert surtout aux tests de source. Ne lancez pas START.bat depuis le ZIP : extrayez tout.

Au premier démarrage choisissez un workspace séparé, par exemple `TaxoData`. Il contient bases, documents, scans, sauvegardes, Output et logs.

Remplissez : entreprise → employés/conducteurs → véhicules → itinéraires → numérotation → plannings → temps de travail. Faites une sauvegarde avant usage réel, changements massifs ou mise à jour.

Stable 10.28-r3 prend en charge l’ukrainien, l’anglais, l’allemand, l’espagnol, le français, le coréen, le japonais et le chinois simplifié. Choisissez **Langue** dans le menu. Le choix est enregistré et appliqué après redémarrage. La localisation ne modifie que l’affichage et ne réécrit ni les données de travail ni les formulaires officiels ukrainiens.

Pour SMB/NAS respectez le verrou du workspace. Avec OneDrive/Dropbox/Google Drive fermez le premier Taxo, attendez la synchronisation puis ouvrez le second.

Après mise à jour vérifiez démarrage, workspace, un rôle, une journée, un document véhicule, le catalogue et backup/restore.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Dans la ligne 10.28, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
