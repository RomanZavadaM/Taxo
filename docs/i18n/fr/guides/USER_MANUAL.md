# Manuel utilisateur Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **État de la version — 08.12.2026 :** **Stable/Latest = v10.29-r1**, source exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets Stable aux noms propres. **Current Test = v10.29-r3**, source exacte immuable `8aaf225787548759f9e2c31416a16d9e1c809159`, 8 assets, prerelease=true ; START **1968/1968 PASS**, Windows/Windows 7/macOS Intel+ARM SUCCESS, Defender/intégrité PASS ; publication #48076529394 / exécution #153 SUCCESS. r3 est une étape limitée de l'Issue #290 sans changement de comportement : `monthly_shift_report_filename`, `_monthly_shift_print_cell` et `_split_month_days_a4` ont été déplacés de `main.py` vers `src/taxo/monthly_shift_values.py` ; `main.py` 15 120 → 15 057 lignes. L'UI, la DB/le schéma, plan/réel, les calculs et le contenu des rapports, le stockage/sauvegarde, les formulaires officiels et les données utilisateur sont inchangés. Les Issues #164/#290/#556 restent OPEN.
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

## Stable 10.29-r1 — mise à jour

- Stable/Latest est **v10.29-r1**, source produit exacte `f91b204013de3eed8ce475dd88cfb422e39dffdf`, avec 8 assets canoniques.
- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.
- Les paquets Stable publiés utilisent des noms propres `Taxo_v10_29_r1_...` sans le marqueur interne `candidate`. Les 7 assets ZIP/EXE/START n’ont pas été reconstruits et conservent les mêmes asset ID/SHA-256 ; seul le manifeste checksum a été actualisé pour les nouveaux noms.
- Les données du workspace restent hors du release. Faites un backup avant la mise à jour ; 10.29-r1 ne nécessite aucune migration de données.
