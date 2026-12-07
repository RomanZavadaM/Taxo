# Administration Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r10**, source exacte `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets ; START 1944/1944, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47789161383 SUCCESS. r10 est une extraction d’architecture limitée de l’Issue #290 : `_merge_dt_intervals` et `_subtract_dt_intervals` ont été déplacés de `main.py` vers `src/taxo/datetime_intervals.py` ; `main.py` 15 172 → 15 141 lignes. Aucun changement de UI, DB/schéma, plan/fact, règles d’attestation, storage/backup, formulaires officiels ou comportement utilisateur. Issue #290 reste OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Le workspace contient toutes les données modifiables et reste séparé du programme. Il peut être local, SMB/NAS ou synchronisé ; une seule instance doit le posséder selon le verrou.

Dans un dossier cloud, ne travaillez jamais simultanément depuis deux machines.

Utilisez des sauvegardes légères régulières et des copies complètes périodiques. Avant mise à jour, import massif ou correction en bloc, sauvegardez. Le restore doit vérifier bases et fichiers, pas seulement les chemins.

Mettre à jour le programme ne remplace pas le workspace. Ensuite vérifiez démarrage, workspace, personnel, documents véhicule, temps, catalogue et backup.

10.27-r3 enregistre la locale UI comme réglage ; changer de langue ne migre ni ne traduit la base.

Utilisez seulement les releases officielles et vérifiez SHA-256. Les paquets Windows/Win7 passent les contrôles malware/intégrité. Les nouvelles dépendances doivent respecter les licences ; PyMuPDF/fitz est interdit.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
