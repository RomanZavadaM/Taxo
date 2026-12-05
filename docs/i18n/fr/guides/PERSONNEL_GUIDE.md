# Travail avec le personnel

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r5**, source exacte `0e225accbfcf37a19fffc6e6608a8e1e351967e7`, 8 assets ; START 1918/1918, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47532974349 SUCCESS. r5 unifie les rapports : **choisir le format → une seule action « Enregistrer… »** pour P-5, l’état des documents véhicule et les rapports de temps ; P-5 a une seule action « Ouvrir le dernier » ; le libellé Contrôle №340 est harmonisé. Calculs, DB/schéma, plan/fact, storage/backup, helpers de nom et routes de navigation restent inchangés.
<!-- TAXO_RELEASE_STATE_END -->

## P-5 dans Current Test 10.28-r5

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
