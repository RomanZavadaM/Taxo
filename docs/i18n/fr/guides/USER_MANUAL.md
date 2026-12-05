# Manuel utilisateur Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État des versions — 05.12.2026 :** Stable/Latest est **v10.28-r3**. Current Test est **v10.28-r7**, source exacte `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`, 8 assets ; START 1929/1929, Windows/Windows 7/macOS Intel+ARM et Defender/intégrité sont PASS ; publisher #47552575001 SUCCESS. r7 aligne le menu **« Sections »** sur la navigation du personnel : une seule route canonique **« Personnel »** → Registre reste dans la navigation ordinaire ; les entrées en double **« Feuille de temps »** et **« Planning des conducteurs »** sont retirées uniquement de ce menu, tandis que les routes legacy/core/service et les fonctions restent disponibles via Personnel/compatibilité. DB/schéma, plan/fact, calculs, storage/backup, contenu des rapports, helpers de nom et formulaires officiels sont inchangés.
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — enregistrement unifié des rapports

Pour P-5, **État des documents des véhicules** et les rapports de temps, choisissez d’abord **PDF — pour impression** ou **Excel — pour modification**, puis utilisez une seule action **Enregistrer…**. Dans P-5, **Ouvrir le dernier** ouvre le dernier fichier du format choisi. Les boîtes de dialogue utilisent désormais uniformément « Contrôle №340 ». Le contenu et les calculs des rapports restent inchangés.

Pour dispatch, temps de travail, RH, véhicules/itinéraires et contrôle tachygraphe.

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

## Stable 10.28-r3 — mise à jour

- Stable / Latest est **v10.28-r3**, source produit exacte `18a3109524e5ca935d05e89f65baf6f9171d1747`, avec 8 assets vérifiés.
- Par rapport à v10.27-r4, r1/r2 rendent lisibles les noms proposés des DOCX/PDF préparés et retirent les ID internes ; r3 est uniquement architectural et déplace les helpers de planning de route/temps vers `src/taxo/route_schedule.py`.
- r3 ne modifie ni le comportement UI/métier, ni DB/schéma, plan/fact, workspace/stockage, données utilisateur ou formulaires ukrainiens officiels.
- Les données du workspace restent hors du release. Sauvegardez avant mise à jour ; aucune migration de données n’est requise.
