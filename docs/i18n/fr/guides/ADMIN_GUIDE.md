# Administration Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

Sous Windows, extrayez tout le ZIP portable dans un dossier distinct et lancez Taxo.exe. Windows 7 dispose de sa propre version. Sur Mac, choisissez arm64 pour Apple Silicon ou x86_64 pour Intel.

Lorsque vous fermez ou annulez un formulaire modifié concernant un itinéraire, un entretien, une réparation ou un intervalle du chronotachygraphe, choisissez Non pour poursuivre la saisie ou Oui pour abandonner les modifications.

- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.

Le workspace contient toutes les données modifiables et reste séparé du programme. Il peut être local, SMB/NAS ou synchronisé ; une seule instance doit le posséder selon le verrou.

Dans un dossier cloud, ne travaillez jamais simultanément depuis deux machines.

Utilisez des sauvegardes légères régulières et des copies complètes périodiques. Avant mise à jour, import massif ou correction en bloc, sauvegardez. Le restore doit vérifier bases et fichiers, pas seulement les chemins.

Mettre à jour le programme ne remplace pas le workspace. Ensuite vérifiez démarrage, workspace, personnel, documents véhicule, temps, catalogue et backup.

10.27-r3 enregistre la locale UI comme réglage ; changer de langue ne migre ni ne traduit la base.

Utilisez seulement les releases officielles et vérifiez SHA-256. Les paquets Windows/Win7 passent les contrôles malware/intégrité. Les nouvelles dépendances doivent respecter les licences ; PyMuPDF/fitz est interdit.
