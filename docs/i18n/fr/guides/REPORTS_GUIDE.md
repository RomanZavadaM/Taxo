# Rapports et impression

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 10.12.2026 :** **Stable/Latest = v10.29-r8**, source exacte immuable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable aux noms propres, prerelease=false, GitHub Latest. **Stable précédent / rollback = v10.29-r1**. Il n’existe actuellement aucun Current Test plus récent. Publisher de promotion Stable #48631111429 / exécution #159 SUCCESS ; le tag et la source produit n’ont pas été déplacés et le produit n’a pas été recompilé. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS. r8 est une étape Issue #290 sans changement de comportement ; UI, DB/schéma, plan/réel, calculs/rapports, stockage/sauvegarde, formulaires officiels et données utilisateur sont inchangés. Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r8 — mise à jour

- Stable/Latest est **v10.29-r8**, source produit exacte `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les noms des assets Stable sur GitHub utilisent le format propre `Taxo_v10_29_r8_...`, mais les **ZIP portables** publiés créent encore, après extraction, un dossier de premier niveau contenant `candidate_r8`. Il s’agit d’un problème connu de packaging de 10.29-r8 identifié lors de l’audit final de release-readiness ; `Taxo.exe` / `Taxo.app` indiquent toujours la version 10.29-r8.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r8 ne nécessite aucune migration de données.
