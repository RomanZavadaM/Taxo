# Tachygraphe

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 08.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets Stable aux noms propres. **Current Test = v10.29-r2**, source exacte immuable `a91e96f5ebac7c792f7358156914079babd7a669`, 8 assets, prerelease=true ; START exact-source **1961/1961 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publisher #48036247867 SUCCESS. r2 est une étape limitée et sans changement de comportement de l’Issue #290 : `MONTH_NAMES_UA`, `fmt_date`, `month_dates` et `month_name_ua` ont été déplacés de `main.py` vers `src/taxo/calendar_values.py` ; `main.py` passe de 15 141 à 15 120 lignes. UI, DB/schéma, plan/fact, rapports, storage/backup, formulaires officiels et données utilisateur restent inchangés. Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Taxo prend en charge les scans de disques analogiques comme domaine source séparé.

Flux : choisir conducteur/véhicule/date → ajouter/ouvrir scan → utiliser la reconnaissance comme candidat → vérifier/modifier les intervalles → confirmer → utiliser rapports/statistiques.

Le scan est stocké avec un ID stable ; le catalogue l’expose en read-only et peut naviguer vers l’enregistrement exact.

La reconnaissance automatique n’est pas un fait confirmé. Elle doit être vérifiée avant utilisation dans l’analyse du temps. La base tachygraphe et les octets des scans participent à la sauvegarde selon les règles établies.

## Stable 10.29-r1 — mise à jour

- Stable/Latest est **v10.29-r1**, source produit exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les paquets Stable publiés utilisent des noms propres `Taxo_v10_29_r1_...` sans le marqueur interne `candidate`. Les 7 assets ZIP/EXE/START n’ont pas été reconstruits et conservent les mêmes asset ID/SHA-256 ; seul le manifeste checksum a été actualisé pour les nouveaux noms.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r1 ne nécessite aucune migration de données.
