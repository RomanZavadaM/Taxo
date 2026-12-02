# Exploitation et STOIR

Exploitation couvre itinéraires, paires conducteur–véhicule, feuilles de route, ordres et documents préparés.

Les ordres peuvent contenir plusieurs employés/véhicules et des paires explicites ; les participants restent modifiables. Le papier signé reste primaire lorsque le processus de l’entreprise le prévoit.

Les feuilles de route sont des documents de sortie issus du plan/itinéraire, avec calendrier, trajets multi-jours, odomètre plan/réel, affectations et avertissements.

STOIR conserve les faits de maintenance/réparation et les demandes séparées. Les vrais fichiers joints à un événement/demande sont copiés dans `Data/STOIRDocuments` et liés au véhicule et à l’enregistrement exacts. Les originaux ne sont pas déplacés/supprimés ; taille/hash et limites du workspace sont vérifiés. La sauvegarde complète inclut fichiers et métadonnées.
