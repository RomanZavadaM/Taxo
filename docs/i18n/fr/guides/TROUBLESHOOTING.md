# Dépannage

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 06.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r9**, source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets ; START 1938/1938 et tous les gates plateforme/sécurité PASS ; publisher #47690626094 SUCCESS. r9 : Issue #290, 12 helpers purs déplacés de `main.py` vers `src/taxo/worklog_segments.py`; 15 414 → 15 172 lignes. UI/DB/storage/formulaires/comportement inchangés ; #290 OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo ne démarre pas :** extrayez/installez le paquet complet ; ne lancez pas START.bat depuis le ZIP.

**Workspace inaccessible :** vérifiez chemin, droits et verrou. Pour les dossiers synchronisés, attendez la synchro et évitez l’usage parallèle.

**Copie de document manquante :** un chemin en base ne prouve pas l’existence des octets. Vérifiez le stockage géré et une sauvegarde complète ; sans source/backup, l’original ne peut être recréé.

**Rapport sans réel :** plan et réel sont distincts ; saisissez/confirmez le réel ou utilisez une option explicite autorisant le plan.

**Langue inchangée :** 10.27-r3 applique la langue enregistrée après redémarrage.

**Mauvaise langue d’installateur :** relancez et choisissez l’une des huit langues. La langue de l’application se choisit séparément.

Après mise à jour vérifiez démarrage, workspace, rôle, document véhicule, journée, catalogue et backup/restore.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
