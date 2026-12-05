# Documentation Taxo — Français

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 04.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r4**, source produit exacte `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets ; START 1918/1918, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS. r4 est uniquement architectural : les helpers de durée ont été déplacés vers `src/taxo/duration_values.py` ; comportement utilisateur, DB/schéma, plan/fact, storage/backup, données utilisateur et sorties ukrainiennes officielles sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

Cet arbre contient la documentation actuelle de Taxo en français. L’ukrainien reste la langue canonique des données métier ; la localisation ne modifie que l’affichage.

- r4 est une tranche uniquement architecturale de l’Issue #290 : les helpers de durée passent dans `src/taxo/duration_values.py` ; `main.py` 15 473 → 15 414 ; comportement et contrats de données inchangés.
- r3 est une tranche uniquement architecturale de l’Issue #290 : les helpers de planification de route/temps ont été déplacés vers `src/taxo/route_schedule.py` ; `main.py` 15 580 → 15 473 ; comportement, DB/schéma et stockage inchangés.

## État actuel de la version
- **Stable / Latest :** 10.28-r3, source exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, 8 assets inchangés, prerelease=false, GitHub Latest ; promotion #47406626938 SUCCESS.
- **Current Test :** v10.28-r4, source exacte `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets, prerelease=true ; Stable/Latest reste v10.28-r3.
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
