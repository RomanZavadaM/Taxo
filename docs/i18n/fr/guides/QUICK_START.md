# Démarrage rapide — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 08.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets Stable aux noms propres. **Current Test = v10.29-r3**, source exacte immuable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true ; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publication #48076529394 / exécution #153 SUCCESS. r3 est une étape limitée de l'Issue #290 sans changement de comportement : `monthly_shift_report_filename`, `_monthly_shift_print_cell` et `_split_month_days_a4` ont été déplacés de `main.py` vers `src/taxo/monthly_shift_values.py` ; `main.py` 15 120 → 15 057 lignes. L'UI, la DB/le schéma, plan/réel, les calculs et le contenu des rapports, le stockage/sauvegarde, les formulaires officiels et les données utilisateur sont inchangés. Les Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Windows propose Setup et Portable ; Windows 7 SP1 x64 utilise le paquet Windows7_x64. macOS propose arm64/x86_64. START.bat sert surtout aux tests de source. Ne lancez pas START.bat depuis le ZIP : extrayez tout.

Au premier démarrage choisissez un workspace séparé, par exemple `TaxoData`. Il contient bases, documents, scans, sauvegardes, Output et logs.

Remplissez : entreprise → employés/conducteurs → véhicules → itinéraires → numérotation → plannings → temps de travail. Faites une sauvegarde avant usage réel, changements massifs ou mise à jour.

Stable 10.29-r1 prend en charge l’ukrainien, l’anglais, l’allemand, l’espagnol, le français, le coréen, le japonais et le chinois simplifié. Choisissez **Langue** dans le menu. Le choix est enregistré et appliqué après redémarrage. La localisation ne modifie que l’affichage et ne réécrit ni les données de travail ni les formulaires officiels ukrainiens.

Pour SMB/NAS respectez le verrou du workspace. Avec OneDrive/Dropbox/Google Drive fermez le premier Taxo, attendez la synchronisation puis ouvrez le second.

Après mise à jour vérifiez démarrage, workspace, un rôle, une journée, un document véhicule, le catalogue et backup/restore.

## Stable 10.29-r1 — mise à jour

- Stable/Latest est **v10.29-r1**, source produit exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les paquets Stable publiés utilisent des noms propres `Taxo_v10_29_r1_...` sans le marqueur interne `candidate`. Les 7 assets ZIP/EXE/START n’ont pas été reconstruits et conservent les mêmes asset ID/SHA-256 ; seul le manifeste checksum a été actualisé pour les nouveaux noms.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r1 ne nécessite aucune migration de données.
