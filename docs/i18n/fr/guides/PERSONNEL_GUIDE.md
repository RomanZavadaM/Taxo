# Travail avec le personnel

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 06.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r9**, source exacte `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets ; START 1938/1938, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47690626094 SUCCESS. r9 est une extraction d’architecture limitée de l’Issue #290 : 12 helpers purs de normalisation/intégrité des segments de travail ont été déplacés de `main.py` vers `src/taxo/worklog_segments.py` ; `main.py` 15 414 → 15 172 lignes. Aucun changement de UI, DB/schéma, plan/fact, storage/backup, formulaires officiels ou comportement utilisateur. Issue #290 reste OPEN.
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
