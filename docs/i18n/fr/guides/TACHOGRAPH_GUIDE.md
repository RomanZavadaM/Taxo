# Tachygraphe

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r6**, source exacte `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`, 8 assets ; START 1924/1924, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47541771131 SUCCESS. r6 supprime les entrées de niveau supérieur en double du bloc personnel : une seule entrée visible **« Personnel »**, avec navigation locale **Registre / Planification / Feuille de temps / Rapports** ; le planning des conducteurs reste accessible via Personnel → Planification. Les routes legacy/core/service sont conservées. DB/schéma, plan/fact, calculs, storage/backup, contenu des rapports, helpers de nom et formulaires officiels sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

Taxo prend en charge les scans de disques analogiques comme domaine source séparé.

Flux : choisir conducteur/véhicule/date → ajouter/ouvrir scan → utiliser la reconnaissance comme candidat → vérifier/modifier les intervalles → confirmer → utiliser rapports/statistiques.

Le scan est stocké avec un ID stable ; le catalogue l’expose en read-only et peut naviguer vers l’enregistrement exact.

La reconnaissance automatique n’est pas un fait confirmé. Elle doit être vérifiée avant utilisation dans l’analyse du temps. La base tachygraphe et les octets des scans participent à la sauvegarde selon les règles établies.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
