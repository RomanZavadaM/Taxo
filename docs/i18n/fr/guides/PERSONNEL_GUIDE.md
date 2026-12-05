# Travail avec le personnel

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r7**, source exacte `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets ; START 1929/1929, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47552575001 SUCCESS. r7 aligne le menu **« Sections »** sur la navigation du personnel : une seule route canonique **« Personnel »** → Registre reste dans la navigation ordinaire ; les entrées en double **« Feuille de temps »** et **« Planning des conducteurs »** sont retirées uniquement de ce menu, tandis que les routes legacy/core/service et les fonctions restent disponibles via Personnel/compatibilité. DB/schéma, plan/fact, calculs, storage/backup, contenu des rapports, helpers de nom et formulaires officiels sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

## Navigation du personnel dans Current Test 10.28-r6

Utilisez l’unique entrée de niveau supérieur **Personnel**. À l’intérieur, passez entre **Registre / Planification / Feuille de temps / Rapports**. Le planning des conducteurs existant reste accessible via **Personnel → Planification**. Les routes legacy/core/service sont conservées en interne pour compatibilité ; les données du personnel, les règles plan/fact et les calculs ne changent pas.


## UX du rapport P-5 depuis 10.28-r5 (toujours valable en r6)

Dans Personnel → Rapports, choisissez **PDF — pour impression** ou **Excel — pour modification**, puis **Enregistrer…**. **Ouvrir le dernier** suit le format choisi. Les données P-5, règles plan/fact et le contenu du rapport sont inchangés.

Saisissez chaque employé une seule fois. Données d’emploi et rôles spéciaux sont séparés ; les rôles ont des périodes pour préserver l’historique.

Les XLSX officiels pris en charge sont détectés et prévisualisés. On peut comparer, compléter les champs vides ou accepter les changements sans conflit. Les valeurs externes vides n’effacent jamais automatiquement les données locales.

Pour les documents, **obligatoire** et **contrôler la validité** sont indépendants. Les copies gérées sont dans `Data/EmployeeDocuments` ; archiver une ancienne copie ne supprime pas l’obligation.

Le planning mensuel prend en charge Lun–Ven, 2/2, 3/3, tous les jours et jours choisis. Le planning détaillé ajoute rôles, heures exactes, D+, lieux et cycles. Les faits/absences ne sont pas écrasés silencieusement. Le planning itinéraire conducteur reste spécialisé et séparé.

Les régimes définissent les normes ; huit heures ne sont pas universelles. Les absences ont priorité sans supprimer le plan historique.

P-5 et balances distinguent plan et réel ; s’il n’existe que le plan, l’utilisateur décide explicitement de son usage dans le rapport.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
