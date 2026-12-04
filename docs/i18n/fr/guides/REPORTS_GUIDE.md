# Rapports et impression

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 04.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r4**, source produit exacte `2e08336a507d2599d666b3354870964e8a7f40df`, 8 assets ; START 1918/1918, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS. r4 est uniquement architectural : les helpers de durée ont été déplacés vers `src/taxo/duration_values.py` ; comportement utilisateur, DB/schéma, plan/fact, storage/backup, données utilisateur et sorties ukrainiennes officielles sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

Taxo produit PDF et/ou Excel pour feuilles de temps, plannings, personnel, contrôle travail/repos conducteur, registre 60 jours, feuilles de route, attestations d’activités, état des documents véhicules et autres registres.

Les faits manquants ne sont pas inventés. PDF vise l’impression ; Excel l’édition/analyse contrôlée. Vérifiez avant usage officiel. Signature papier et scan sont distincts. Output généré ne devient pas automatiquement document source.

Pour les plannings personnel, sélectionnez explicitement les personnes. Les rapports de documents véhicules dépendent de la date ; le contrôle local est indépendant du rapprochement registre.

PDF/images peuvent être vus en interne ; DOCX s’ouvre à l’extérieur selon le cas. Si un fichier généré manque, régénérez-le depuis son enregistrement propriétaire.

## Noms de fichier du rapport des documents véhicule — 10.27-r7
Le nom proposé pour PDF/XLSX contient désormais la date du rapport, le périmètre des véhicules (`en exploitation` ou `tous`) et le périmètre des états (`problèmes/alertes` ou `tous les états`). Le contenu et les filtres ne changent pas ; seul le risque de collision entre plusieurs sélections est supprimé.

## Nom PDF du Contrôle №340 — 10.27-r8
Pour **Contrôle №340 / bilan d’un conducteur**, le nom PDF proposé est désormais `Контроль_340_YYYY-MM_<nom>.pdf` au lieu de `Аналіз_340_<nom>_YYYY_MM.pdf`. Les calculs, le contenu PDF et les données du rapport restent inchangés ; seul le nom proposé change.


## Fallback du nom du planning mensuel simple — 10.27-r9
Pour un seul employé sans nom, Taxo ne propose plus `ID-...` dans le nom PDF/XLSX. Il utilise `працівник-<matricule>` si un matricule existe, sinon `працівник-<Taxo-ID>`. Les noms des employés nommés et des sélections multiples, les données et le contenu du document restent inchangés.

## Nom de la copie DOCX modifiable — 10.27-r10
Taxo propose `<nom-original>_копія-для-редагування.docx`; sans chemin source, `Підготовлений_документ_копія-для-редагування.docx`. Le document, le snapshot, l’enregistrement, le catalogue et le stockage restent inchangés.

## Architecture du planning de route — 10.28-r3
10.28-r3 ne change ni le contenu des rapports ni les règles d’impression. Le parser/serializer des points de route et les helpers de temps partagés ont été déplacés ensemble de `main.py` vers `src/taxo/route_schedule.py`, sans dupliquer `time_to_minutes`. L’API historique `main.<name>` reste disponible. Les valeurs de route des feuilles de route, le passage de minuit, DB/schéma, plan/réel, stockage et formulaires ukrainiens officiels restent inchangés.

## Nom du DOCX préparé — 10.28-r2
Le nom DOCX proposé est désormais `<titre>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` et n’expose plus l’identifiant interne du snapshot. Pour une date ancienne/invalide, `дата-невідома` est utilisé. Snapshot, provenance, enregistrement, stockage et contenu DOCX restent inchangés.

## Nom du PDF préparé — 10.28-r2
Pour une copie PDF contrôlée, Taxo propose `<titre>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf` ; les anciens horodatages illisibles utilisent `дата-невідома`. L’ID interne n’est plus affiché. Le contenu PDF et la provenance restent inchangés.

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
