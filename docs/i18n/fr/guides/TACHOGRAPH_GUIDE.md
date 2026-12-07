# Tachygraphe

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** Stable/Latest reste **v10.28-r3**. Current Test est **v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets ; START exact-source **1949/1949 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publisher #47823128673 SUCCESS. r1 corrige la régression de navigation introduite en 10.28-r6/r7 : les accès principaux directs **Feuille de temps**, **Plannings** et **Rapports** sont rétablis. **Employés → Registre / Planification / Feuille de temps / Rapports** reste un chemin supplémentaire. Les tests de régression exigent désormais la présence de ces accès principaux. DB/schéma, plan/fact, storage/backup et formulaires officiels restent inchangés. Issues #164/#556 restent OPEN pour l’acceptation UX/manuelle plus large.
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
