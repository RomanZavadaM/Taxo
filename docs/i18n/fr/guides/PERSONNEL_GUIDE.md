# Travail avec le personnel

Saisissez chaque employé une seule fois. Données d’emploi et rôles spéciaux sont séparés ; les rôles ont des périodes pour préserver l’historique.

Les XLSX officiels pris en charge sont détectés et prévisualisés. On peut comparer, compléter les champs vides ou accepter les changements sans conflit. Les valeurs externes vides n’effacent jamais automatiquement les données locales.

Pour les documents, **obligatoire** et **contrôler la validité** sont indépendants. Les copies gérées sont dans `Data/EmployeeDocuments` ; archiver une ancienne copie ne supprime pas l’obligation.

Le planning mensuel prend en charge Lun–Ven, 2/2, 3/3, tous les jours et jours choisis. Le planning détaillé ajoute rôles, heures exactes, D+, lieux et cycles. Les faits/absences ne sont pas écrasés silencieusement. Le planning itinéraire conducteur reste spécialisé et séparé.

Les régimes définissent les normes ; huit heures ne sont pas universelles. Les absences ont priorité sans supprimer le plan historique.

P-5 et balances distinguent plan et réel ; s’il n’existe que le plan, l’utilisateur décide explicitement de son usage dans le rapport.
