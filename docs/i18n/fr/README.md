# Documentation Taxo — Français

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r10**, source exacte `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`, 8 assets ; START 1944/1944, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47789161383 SUCCESS. r10 est une extraction d’architecture limitée de l’Issue #290 : `_merge_dt_intervals` et `_subtract_dt_intervals` ont été déplacés de `main.py` vers `src/taxo/datetime_intervals.py` ; `main.py` 15 172 → 15 141 lignes. Aucun changement de UI, DB/schéma, plan/fact, règles d’attestation, storage/backup, formulaires officiels ou comportement utilisateur. Issue #290 reste OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Cet arbre contient la documentation actuelle de Taxo en français. L’ukrainien reste la langue canonique des données métier ; la localisation ne modifie que l’affichage.

- r5 est un changement UX de l’Issue #164 : choix du format + une action Enregistrer pour P-5, l’état des documents véhicule et les rapports de temps ; le libellé Contrôle №340 est unifié.
- r4 est une tranche uniquement architecturale de l’Issue #290 : les helpers de durée passent dans `src/taxo/duration_values.py` ; `main.py` 15 473 → 15 414 ; comportement et contrats de données inchangés.
- r3 est une tranche uniquement architecturale de l’Issue #290 : les helpers de planification de route/temps ont été déplacés vers `src/taxo/route_schedule.py` ; `main.py` 15 580 → 15 473 ; comportement, DB/schéma et stockage inchangés.

## État actuel de la version
- **Stable / Latest :** 10.28-r3, source exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets inchangés, prerelease=false, GitHub Latest ; promotion #47406626938 SUCCESS.
- **Current Test :** v10.28-r9, source exacte `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`, 8 assets, prerelease=true ; START 1938/1938 + contrôles plateforme/sécurité PASS ; publisher #47690626094 SUCCESS.
- r1 retire l’identifiant interne du snapshot du nom proposé du DOCX préparé et utilise un horodatage lisible + la révision.
- Issue #164 reste ouverte ; Issue #556 reste ouverte pour la validation manuelle DPI/navigation.
- Test précédent : 10.28-r2.
## Guides
- [Démarrage rapide](guides/QUICK_START.md)
- [Manuel utilisateur](guides/USER_MANUAL.md)
- [Administration et sauvegarde](guides/ADMIN_GUIDE.md)
- [Personnel](guides/PERSONNEL_GUIDE.md)
- [Rapports](guides/REPORTS_GUIDE.md)
- [Exploitation et STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [Tachygraphe](guides/TACHOGRAPH_GUIDE.md)
- [Dépannage](guides/TROUBLESHOOTING.md)

## Système
- [Vue d’ensemble](SYSTEM_OVERVIEW.md)
- [Modèle de données et stockage](DATA_MODEL_AND_STORAGE.md)
- [Stockage documentaire et IA](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [État du produit](PRODUCT_STATUS.md)
- [Juridique et copyright](LEGAL_AND_COPYRIGHT.md)

Les WORKLOG, notes de version et audits historiques restent dans l’historique canonique et ne sont pas réécrits rétroactivement.
