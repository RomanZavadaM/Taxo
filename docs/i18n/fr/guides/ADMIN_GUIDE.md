# Administration Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 08.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets Stable aux noms propres. **Current Test = v10.29-r3**, source exacte immuable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true ; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publication #48076529394 / exécution #153 SUCCESS. r3 est une étape limitée de l'Issue #290 sans changement de comportement : `monthly_shift_report_filename`, `_monthly_shift_print_cell` et `_split_month_days_a4` ont été déplacés de `main.py` vers `src/taxo/monthly_shift_values.py` ; `main.py` 15 120 → 15 057 lignes. L'UI, la DB/le schéma, plan/réel, les calculs et le contenu des rapports, le stockage/sauvegarde, les formulaires officiels et les données utilisateur sont inchangés. Les Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Le workspace contient toutes les données modifiables et reste séparé du programme. Il peut être local, SMB/NAS ou synchronisé ; une seule instance doit le posséder selon le verrou.

Dans un dossier cloud, ne travaillez jamais simultanément depuis deux machines.

Utilisez des sauvegardes légères régulières et des copies complètes périodiques. Avant mise à jour, import massif ou correction en bloc, sauvegardez. Le restore doit vérifier bases et fichiers, pas seulement les chemins.

Mettre à jour le programme ne remplace pas le workspace. Ensuite vérifiez démarrage, workspace, personnel, documents véhicule, temps, catalogue et backup.

10.27-r3 enregistre la locale UI comme réglage ; changer de langue ne migre ni ne traduit la base.

Utilisez seulement les releases officielles et vérifiez SHA-256. Les paquets Windows/Win7 passent les contrôles malware/intégrité. Les nouvelles dépendances doivent respecter les licences ; PyMuPDF/fitz est interdit.

## Stable 10.29-r1 — mise à jour

- Stable/Latest est **v10.29-r1**, source produit exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les paquets Stable publiés utilisent des noms propres `Taxo_v10_29_r1_...` sans le marqueur interne `candidate`. Les 7 assets ZIP/EXE/START n’ont pas été reconstruits et conservent les mêmes asset ID/SHA-256 ; seul le manifeste checksum a été actualisé pour les nouveaux noms.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r1 ne nécessite aucune migration de données.
