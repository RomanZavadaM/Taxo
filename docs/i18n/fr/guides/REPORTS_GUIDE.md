# Rapports et impression

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 06.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r8**, source exacte `1c033aaacb8f725de4b4c70b57b6499303db5765`, 8 assets ; START 1931/1931, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47681414488 SUCCESS. r8 corrige un rognage confirmé dans le rapport **« État des documents du véhicule »** sur un petit viewport en plaçant la date, les filtres, le résumé et les actions sur des lignes séparées. Les données du rapport, le contenu PDF/XLSX, DB/schéma, plan/fact, le helper de nom et storage/backup sont inchangés. Issue #556 reste OPEN pour DPI physique/manuel et une validation UI plus large.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r8 — rapport des documents du véhicule sur petit viewport

Dans **« État des documents du véhicule »**, la date, les deux filtres, le résumé et les actions utilisent maintenant des lignes séparées, afin que les contrôles confirmés restent accessibles dans le viewport de stress Tk déterministe 900×540. Les données, règles d'expiration, contenus PDF/XLSX, helper de nom et storage ne changent pas ; #556 reste ouvert pour DPI physique et une validation UI manuelle plus large.


## 10.28-r5 — enregistrement unifié des rapports

Pour P-5, **État des documents des véhicules** et les rapports de temps, choisissez d’abord **PDF — pour impression** ou **Excel — pour modification**, puis utilisez une seule action **Enregistrer…**. Dans P-5, **Ouvrir le dernier** ouvre le dernier fichier du format choisi. Les boîtes de dialogue utilisent désormais uniformément « Contrôle №340 ». Le contenu et les calculs des rapports restent inchangés.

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
