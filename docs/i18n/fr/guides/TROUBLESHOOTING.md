# Dépannage

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r7**, source exacte `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets ; START 1929/1929, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47552575001 SUCCESS. r7 aligne le menu **« Sections »** sur la navigation du personnel : une seule route canonique **« Personnel »** → Registre reste dans la navigation ordinaire ; les entrées en double **« Feuille de temps »** et **« Planning des conducteurs »** sont retirées uniquement de ce menu, tandis que les routes legacy/core/service et les fonctions restent disponibles via Personnel/compatibilité. DB/schéma, plan/fact, calculs, storage/backup, contenu des rapports, helpers de nom et formulaires officiels sont inchangés.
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
