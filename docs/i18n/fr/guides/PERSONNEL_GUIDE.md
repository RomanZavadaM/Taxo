# Travail avec le personnel

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 10.12.2026 :** **Stable/Latest = v10.29-r8**, source exacte immuable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable aux noms propres, prerelease=false, GitHub Latest. **Stable précédent / rollback = v10.29-r1**. Il n’existe actuellement aucun Current Test plus récent. Publisher de promotion Stable #48631111429 / exécution #159 SUCCESS ; le tag et la source produit n’ont pas été déplacés et le produit n’a pas été recompilé. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS. r8 est une étape Issue #290 sans changement de comportement ; UI, DB/schéma, plan/réel, calculs/rapports, stockage/sauvegarde, formulaires officiels et données utilisateur sont inchangés. Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->


Utilisez l’unique entrée de niveau supérieur **Personnel**. À l’intérieur, passez entre **Registre / Planification / Feuille de temps / Rapports**. Le planning des conducteurs existant reste accessible via **Personnel → Planification**. Les routes legacy/core/service sont conservées en interne pour compatibilité ; les données du personnel, les règles plan/fact et les calculs ne changent pas.


## UX du rapport P-5 depuis 10.28-r5 (toujours valable en r6)

Dans Personnel → Rapports, choisissez **PDF — pour impression** ou **Excel — pour modification**, puis **Enregistrer…**. **Ouvrir le dernier** suit le format choisi. Les données P-5, règles plan/fact et le contenu du rapport sont inchangés.

Saisissez chaque employé une seule fois. Données d’emploi et rôles spéciaux sont séparés ; les rôles ont des périodes pour préserver l’historique.

Les XLSX officiels pris en charge sont détectés et prévisualisés. On peut comparer, compléter les champs vides ou accepter les changements sans conflit. Les valeurs externes vides n’effacent jamais automatiquement les données locales.

Pour les documents, **obligatoire** et **contrôler la validité** sont indépendants. Les copies gérées sont dans `Data/EmployeeDocuments` ; archiver une ancienne copie ne supprime pas l’obligation.

Le planning mensuel prend en charge Lun–Ven, 2/2, 3/3, tous les jours et jours choisis. Le planning détaillé ajoute rôles, heures exactes, D+, lieux et cycles. Les faits/absences ne sont pas écrasés silencieusement. Le planning itinéraire conducteur reste spécialisé et séparé.

Les régimes définissent les normes ; huit heures ne sont pas universelles. Les absences ont priorité sans supprimer le plan historique.

P-5 et balances distinguent plan et réel ; s’il n’existe que le plan, l’utilisateur décide explicitement de son usage dans le rapport.

## Stable 10.29-r8 — mise à jour

- Stable/Latest est **v10.29-r8**, source produit exacte `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les noms des assets Stable sur GitHub utilisent le format propre `Taxo_v10_29_r8_...`, mais les **ZIP portables** publiés créent encore, après extraction, un dossier de premier niveau contenant `candidate_r8`. Il s’agit d’un problème connu de packaging de 10.29-r8 identifié lors de l’audit final de release-readiness ; `Taxo.exe` / `Taxo.app` indiquent toujours la version 10.29-r8.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r8 ne nécessite aucune migration de données.
