# Démarrage rapide — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec les mêmes 8 assets canoniques. START **1949/1949 PASS** ; Windows/Windows 7/macOS Intel+ARM SUCCESS ; Defender/intégrité PASS. Le publisher Test #47823128673 et le publisher de promotion Stable #47826029577 ont réussi ; la promotion a réutilisé le même tag, la même source et les mêmes assets sans rebuild ni déplacement du tag. Stable précédent / rollback : **v10.28-r3**. r1 rétablit les accès directs **Feuille de temps / Plannings / Rapports** tout en conservant **Employés → Registre / Planification / Feuille de temps / Rapports** comme chemin supplémentaire. DB/schéma, plan/fact, storage/backup et formulaires officiels restent inchangés. Issues #164/#556 restent OPEN pour une validation UX/manuelle plus large.
<!-- TAXO_RELEASE_STATE_END -->

Pour le travail normal, utilisez **Stable/Latest 10.28-r3**. Current Test est v10.28-r9 ; Stable/Latest reste v10.28-r3.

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
