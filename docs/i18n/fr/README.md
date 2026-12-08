# Documentation Taxo — Français

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 08.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets Stable aux noms propres. **Current Test = v10.29-r3**, source exacte immuable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true ; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publication #48076529394 / exécution #153 SUCCESS. r3 est une étape limitée de l'Issue #290 sans changement de comportement : `monthly_shift_report_filename`, `_monthly_shift_print_cell` et `_split_month_days_a4` ont été déplacés de `main.py` vers `src/taxo/monthly_shift_values.py` ; `main.py` 15 120 → 15 057 lignes. L'UI, la DB/le schéma, plan/réel, les calculs et le contenu des rapports, le stockage/sauvegarde, les formulaires officiels et les données utilisateur sont inchangés. Les Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->

Cet arbre contient la documentation actuelle de Taxo en français. L’ukrainien reste la langue canonique des données métier ; la localisation ne modifie que l’affichage.

- r5 est un changement UX de l’Issue #164 : choix du format + une action Enregistrer pour P-5, l’état des documents véhicule et les rapports de temps ; le libellé Contrôle №340 est unifié.
- r4 est une tranche uniquement architecturale de l’Issue #290 : les helpers de durée passent dans `src/taxo/duration_values.py` ; `main.py` 15 473 → 15 414 ; comportement et contrats de données inchangés.
- r3 est une tranche uniquement architecturale de l’Issue #290 : les helpers de planification de route/temps ont été déplacés vers `src/taxo/route_schedule.py` ; `main.py` 15 580 → 15 473 ; comportement, DB/schéma et stockage inchangés.

## État actuel de la version
- **Stable / Latest :** **10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, 8 assets inchangés, prerelease=false, GitHub Latest ; promotion Stable #47826029577 SUCCESS.
- **Stable précédent / rollback :** 10.28-r3.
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
