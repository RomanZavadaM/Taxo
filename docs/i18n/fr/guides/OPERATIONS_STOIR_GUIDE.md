# Exploitation et STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Faites défiler l’aperçu de l’ordre. Les commandes de création, d’impression et de fermeture restent accessibles. Seuls les ordres modifiables proposent la commande de modification.

Lorsque vous fermez ou annulez un formulaire modifié concernant un itinéraire, un entretien, une réparation ou un intervalle du chronotachygraphe, choisissez Non pour poursuivre la saisie ou Oui pour abandonner les modifications.

Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.

Exploitation couvre itinéraires, paires conducteur–véhicule, feuilles de route, ordres et documents préparés.

Les ordres peuvent contenir plusieurs employés/véhicules et des paires explicites ; les participants restent modifiables. Le papier signé reste primaire lorsque le processus de l’entreprise le prévoit.

Les feuilles de route sont des documents de sortie issus du plan/itinéraire, avec calendrier, trajets multi-jours, odomètre plan/réel, affectations et avertissements.

STOIR conserve les faits de maintenance/réparation et les demandes séparées. Les vrais fichiers joints à un événement/demande sont copiés dans `Data/STOIRDocuments` et liés au véhicule et à l’enregistrement exacts. Les originaux ne sont pas déplacés/supprimés ; taille/hash et limites du workspace sont vérifiés. La sauvegarde complète inclut fichiers et métadonnées.
