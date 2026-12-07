# Documentation Taxo — Français

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 07.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec les mêmes 8 assets canoniques. START **1949/1949 PASS** ; Windows/Windows 7/macOS Intel+ARM SUCCESS ; Defender/intégrité PASS. Le publisher Test #47823128673 et le publisher de promotion Stable #47826029577 ont réussi ; la promotion a réutilisé le même tag, la même source et les mêmes assets sans rebuild ni déplacement du tag. Stable précédent / rollback : **v10.28-r3**. r1 rétablit les accès directs **Feuille de temps / Plannings / Rapports** tout en conservant **Employés → Registre / Planification / Feuille de temps / Rapports** comme chemin supplémentaire. DB/schéma, plan/fact, storage/backup et formulaires officiels restent inchangés. Issues #164/#556 restent OPEN pour une validation UX/manuelle plus large.

> **Assets Stable :** les fichiers publiés de 10.29-r1 utilisent des noms propres sans le marqueur interne `candidate` ; version/tag/source produit restent inchangés et les paquets n’ont pas été reconstruits.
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
