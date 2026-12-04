# Documentation Taxo — Français

Cet arbre contient la documentation actuelle de Taxo en français. L’ukrainien reste la langue canonique des données métier ; la localisation ne modifie que l’affichage.

## État des versions
- **Stable / Latest :** 10.27-r4.
- **Current Test :** 10.27-r10, source exacte `57a22e7a3456afb5763748b1daa9de6de986b0eb`, 8 assets, prerelease=true ; publisher #47354066832 SUCCESS.
- r8 modifie uniquement le nom PDF proposé du Contrôle №340 en `Контроль_340_YYYY-MM_<nom>.pdf` ; les calculs et le contenu PDF restent inchangés.
- L’Issue #164 reste ouverte pour la ligne UX/noms de rapports ; l’Issue #556 reste ouverte pour l’acceptation manuelle DPI/navigation.
- Test précédent : 10.27-r8.

- r9 modifie uniquement le fallback du nom de fichier du planning mensuel simple pour un employé sans nom : `працівник-<matricule>` ou `працівник-<Taxo-ID>`; les données et le contenu du document restent inchangés.

- r10 modifie uniquement le nom proposé d’une copie DOCX modifiable vers un nom ukrainien lisible avec `копія-для-редагування`; le contenu et le stockage restent inchangés.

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
