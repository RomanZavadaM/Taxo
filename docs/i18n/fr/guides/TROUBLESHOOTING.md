# Dépannage

<!-- TAXO_RELEASE_STATE_START -->
> **[Version stable 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [Version précédente 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

Si le fichier enregistré ne s’ouvre pas, vérifiez le chemin indiqué. Ouvrez-le depuis ce dossier ou réessayez dans le rapport.

Dans le rapport des documents des véhicules, choisissez PDF ou Excel et enregistrez. « Ouvrir le dernier » rouvre le dernier fichier enregistré dans cette fenêtre. Un changement de format ou une annulation conserve cette référence.

Lorsque vous fermez ou annulez un formulaire modifié concernant un itinéraire, un entretien, une réparation ou un intervalle du chronotachygraphe, choisissez Non pour poursuivre la saisie ou Oui pour abandonner les modifications.

Sauvegardez le dossier de travail avant la mise à jour. Le schéma de la base reste inchangé et aucune migration n’est nécessaire.

- Les accès directs **Feuille de temps / Plannings / Rapports** sont rétablis ; **Employés → Registre / Planification / Feuille de temps / Rapports** reste disponible comme chemin supplémentaire.

**Taxo ne démarre pas :** extrayez/installez le paquet complet ; ne lancez pas START.bat depuis le ZIP.

**Workspace inaccessible :** vérifiez chemin, droits et verrou. Pour les dossiers synchronisés, attendez la synchro et évitez l’usage parallèle.

**Copie de document manquante :** un chemin en base ne prouve pas l’existence des octets. Vérifiez le stockage géré et une sauvegarde complète ; sans source/backup, l’original ne peut être recréé.

**Rapport sans réel :** plan et réel sont distincts ; saisissez/confirmez le réel ou utilisez une option explicite autorisant le plan.

**Langue inchangée :** 10.27-r3 applique la langue enregistrée après redémarrage.

**Mauvaise langue d’installateur :** relancez et choisissez l’une des huit langues. La langue de l’application se choisit séparément.

Après mise à jour vérifiez démarrage, workspace, rôle, document véhicule, journée, catalogue et backup/restore.

## Windows Defender / SmartScreen

Téléchargez les builds prêts à l'emploi uniquement depuis la release Stable officielle et vérifiez le SHA-256 avec `SHA256SUMS_v10_29_r9.txt`. Ne désactivez pas Defender ou SmartScreen globalement. Si Windows bloque ou met un fichier en quarantaine, vérifiez d'abord le checksum et consultez **Sécurité Windows → Historique de protection**. Ne contournez SmartScreen que pour un fichier vérifié de la release officielle ; si le SHA-256 diffère, ne l'exécutez pas.

## macOS bloque l'application

Décompressez complètement le ZIP. Si Gatekeeper bloque `Taxo.app`, vérifiez la provenance depuis la release Stable officielle et le checksum, puis utilisez **Control-clic → Ouvrir** ou **Réglages Système → Confidentialité et sécurité → Ouvrir quand même**. Ne désactivez pas globalement la sécurité macOS.

## Le dossier portable a été déplacé ou les données semblent absentes

Déplacer le dossier du programme ne doit ni déplacer ni supprimer le workspace, stocké séparément. Si une base vide apparaît après le déplacement, ne ressaisissez pas les données : vérifiez d'abord le workspace sélectionné. Pour transférer les données vers un autre ordinateur, utilisez **Copie complète / transfert**.

## Le backup ne s'ouvre pas ou la restauration échoue

Ne décompressez pas manuellement un backup sur un workspace actif et ne remplacez pas des fichiers SQLite isolés. Restaurez avec Taxo dans un dossier nouveau/vide. Si l'archive est endommagée, échoue au contrôle d'intégrité ou qu'un fichier géré requis manque, utilisez une autre sauvegarde vérifiée ; Taxo signale volontairement ces pertes.

## Logs et données de diagnostic sûres

Les journaux techniques se trouvent dans le dossier `Logs` du workspace ; vérifiez aussi `Taxo_errors.log` en cas d'erreur. La version Taxo, OS/architecture, étapes exactes, message/capture d'erreur et log concerné suffisent généralement. Ne publiez pas une base SQLite de travail, des scans ou des documents personnels dans un issue public.
