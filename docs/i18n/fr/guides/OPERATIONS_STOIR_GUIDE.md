# Exploitation et STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r10**, source exacte `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets ; START 1944/1944, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47789161383 SUCCESS. r10 est une extraction d’architecture limitée de l’Issue #290 : `_merge_dt_intervals` et `_subtract_dt_intervals` ont été déplacés de `main.py` vers `src/taxo/datetime_intervals.py` ; `main.py` 15 172 → 15 141 lignes. Aucun changement de UI, DB/schéma, plan/fact, règles d’attestation, storage/backup, formulaires officiels ou comportement utilisateur. Issue #290 reste OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Exploitation couvre itinéraires, paires conducteur–véhicule, feuilles de route, ordres et documents préparés.

Les ordres peuvent contenir plusieurs employés/véhicules et des paires explicites ; les participants restent modifiables. Le papier signé reste primaire lorsque le processus de l’entreprise le prévoit.

Les feuilles de route sont des documents de sortie issus du plan/itinéraire, avec calendrier, trajets multi-jours, odomètre plan/réel, affectations et avertissements.

STOIR conserve les faits de maintenance/réparation et les demandes séparées. Les vrais fichiers joints à un événement/demande sont copiés dans `Data/STOIRDocuments` et liés au véhicule et à l’enregistrement exacts. Les originaux ne sont pas déplacés/supprimés ; taille/hash et limites du workspace sont vérifiés. La sauvegarde complète inclut fichiers et métadonnées.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
