# Manuel utilisateur Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 10.12.2026 :** **Stable/Latest = v10.29-r8**, source exacte immuable `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, 8 assets Stable aux noms propres, prerelease=false, GitHub Latest. **Stable précédent / rollback = v10.29-r1**. Il n’existe actuellement aucun Current Test plus récent. Publisher de promotion Stable #48631111429 / exécution #159 SUCCESS ; le tag et la source produit n’ont pas été déplacés et le produit n’a pas été recompilé. START exact-source **2007/2007 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS. r8 est une étape Issue #290 sans changement de comportement ; UI, DB/schéma, plan/réel, calculs/rapports, stockage/sauvegarde, formulaires officiels et données utilisateur sont inchangés. Issues #164/#290/#556 restent OPEN.
<!-- TAXO_RELEASE_STATE_END -->


## Navigation
Personnel, Suivi du temps, Plannings, Véhicules, Itinéraires, Documents, Tachygraphe, Rapports et Paramètres. Exploitation ajoute ordres, correspondance, briefings, stages et STOIR.

## Personnel
Créez chaque employé une seule fois. Les rôles ont des dates. « Obligatoire » et « contrôler la validité » sont indépendants. Les fichiers choisis sont copiés dans le workspace géré. Les XLSX officiels pris en charge sont prévisualisés ; les champs externes vides n’effacent pas les valeurs locales et les conflits d’identité demandent une revue.

## Plan et temps
Plan et réel restent distincts. Planning mensuel, services, régimes et absences ne doivent pas écraser un fait confirmé. Le planning d’itinéraire du conducteur reste séparé.

## Véhicules/TCC
Fiches avec immatriculation, usage/propriété, odomètre et documents. Plusieurs documents actifs sont possibles ; l’archivage est explicite. TCC et affectation opérationnelle sont séparés.

## Exploitation
Itinéraires avec scénarios temporels exacts. Feuilles de route issues du plan, trajets multi-jours, odomètre et avertissements. Ordres avec employés, véhicules/paires et DOCX/PDF/JPG.

## Documents/correspondance
Le catalogue ne duplique pas les fichiers. **Ouvrir la sélection** ouvre le fichier ; **Aller à la source** ouvre l’enregistrement. Signature papier et scan sont des faits distincts. La correspondance conserve entrants/sortants, pièces jointes, envoi/réception réel, états, délais et dossiers.

## Briefings/STOIR/tachygraphe
Créer un document ne signifie pas réaliser un briefing. STOIR conserve événements/demandes et pièces réelles. La reconnaissance tachygraphe reste candidate jusqu’à validation manuelle.

## Sauvegarde
Sauvegardez régulièrement et faites une copie complète avant migration. Testez la restauration dans un nouvel emplacement.

## Stable 10.29-r8 — mise à jour

- Stable/Latest est **v10.29-r8**, source produit exacte `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les noms des assets Stable sur GitHub utilisent le format propre `Taxo_v10_29_r8_...`, mais les **ZIP portables** publiés créent encore, après extraction, un dossier de premier niveau contenant `candidate_r8`. Il s’agit d’un problème connu de packaging de 10.29-r8 identifié lors de l’audit final de release-readiness ; `Taxo.exe` / `Taxo.app` indiquent toujours la version 10.29-r8.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r8 ne nécessite aucune migration de données.
