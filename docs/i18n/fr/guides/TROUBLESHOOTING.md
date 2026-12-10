# Dépannage

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 10.12.2026 :** **Stable/Latest = v10.29-r8**, source exacte immuable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable aux noms propres, prerelease=false, GitHub Latest. **Stable précédent / rollback = v10.29-r1**. Il n’existe actuellement aucun Current Test plus récent. Publisher de promotion Stable #48631111429 / exécution #159 SUCCESS ; le tag et la source produit n’ont pas été déplacés et le produit n’a pas été recompilé. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS. r8 est une étape Issue #290 sans changement de comportement ; UI, DB/schéma, plan/réel, calculs/rapports, stockage/sauvegarde, formulaires officiels et données utilisateur sont inchangés. Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->

**Taxo ne démarre pas :** extrayez/installez le paquet complet ; ne lancez pas START.bat depuis le ZIP.

**Workspace inaccessible :** vérifiez chemin, droits et verrou. Pour les dossiers synchronisés, attendez la synchro et évitez l’usage parallèle.

**Copie de document manquante :** un chemin en base ne prouve pas l’existence des octets. Vérifiez le stockage géré et une sauvegarde complète ; sans source/backup, l’original ne peut être recréé.

**Rapport sans réel :** plan et réel sont distincts ; saisissez/confirmez le réel ou utilisez une option explicite autorisant le plan.

**Langue inchangée :** 10.27-r3 applique la langue enregistrée après redémarrage.

**Mauvaise langue d’installateur :** relancez et choisissez l’une des huit langues. La langue de l’application se choisit séparément.

Après mise à jour vérifiez démarrage, workspace, rôle, document véhicule, journée, catalogue et backup/restore.

## Stable 10.29-r8 — mise à jour

- Stable/Latest est **v10.29-r8**, source produit exacte `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les noms des assets Stable sur GitHub utilisent le format propre `Taxo_v10_29_r8_...`, mais les **ZIP portables** publiés créent encore, après extraction, un dossier de premier niveau contenant `candidate_r8`. Il s’agit d’un problème connu de packaging de 10.29-r8 identifié lors de l’audit final de release-readiness ; `Taxo.exe` / `Taxo.app` indiquent toujours la version 10.29-r8.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r8 ne nécessite aucune migration de données.
