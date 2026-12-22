# Li-CHARGER 1S — 22 décembre 2026

**Phase C · WAITING_APPROVAL · C7 du 22 décembre 2026.** B12 validée sur `a03308e`, aucune modification depuis la revue à la reprise. A13 validée sur `90b65e6`. [Rapport C7](reports/C.md) · [Plan de montage](reports/C.pdf) · [Recto](images/C-dessus.png) · [Verso](images/C-dessous.png) · [3D](images/C-3D.png) · [PCB](kicad/li-charger-1S.kicad_pcb) · [B12](reports/B.md) · [A13](reports/A.md) · [BOM](BOM.csv) · [SPEC](SPEC.md).

**Prochaine action.** Présenter C7 et attendre accord. Zéro violation DRC, connexion ouverte ou écart de parité avec et sans remplissage sous KiCad 10.0.1. Après accord, reprendre en D avec [D2](reports/D.md) comme historique. Préserver les 1 205 segments et 264 vias si les contrôles le permettent, les réservations User.1/2, les retours Kelvin, TG2 et TG3, les départs CC et TKEY et les 14 contacts TG/TM. Recontrôler les huit plages modifiées, le profil, les plans et budgets A13. Vérification Debian 9.0.2 en attente. D et E à revalider. **Gerbers, pochoir et instructions E8 incompatibles.** Aucune commande. Qualifier les MLCC avant fabrication et vérifier sur émulateur avant toute cellule réelle.

## Historique des révisions précédentes

**E8 validée le 22 décembre 2026 sur `1097c54` avec [Gerber.zip](fabrication/Gerber.zip) et [pochoir recto](fabrication/Gerbers/li-charger-1S-F_Paste.gtp). E7 sur `138213e` validée le 22 décembre 2026.** Signature au verso sur la base E6 `14823ab3a82e`. Recto accepté et hirondelle au verso intégrés au [PCB](kicad/li-charger-1S.kicad_pcb). E5 validée sur `dc3376f` reste la référence précédente. La validation E7 couvre les deux sérigraphies et les livrables mis à jour. [Gerbers et perçages](fabrication/Gerbers/). [Rapport E](reports/E.md) · [Dossier atelier](reports/E.pdf) · [Programmation](fabrication/Programmation.md) · [SHA256](fabrication/SHA256SUMS).

**Phase D · APPROVED — révision D2 sur `5aee966`.** Référence avant correction `6c036e2`. **Base validée.** Modification ciblée A/B11 et placement C6 validés le 20 décembre 2026 sur `9ce5e6c`. D1 refusée le 21 décembre après revue externe. Voir ADR-048, [brochage](reports/MCU.csv), [schéma PDF](reports/B.pdf), [SPEC](SPEC.md) `da2bb06`, [BOM](BOM.csv), [schéma](kicad/li-charger-1S.kicad_sch), [rapport B](reports/B.md), [table LED conservée](reports/LED.csv), [brochage et montage](reports/C.pdf#page=11).

**D2 validée.** [Comparatif C6, D1 et D2](reports/D.md), [11 vues](reports/D.pdf), [DRC](reports/DRC.rpt), [PCB routé](kicad/li-charger-1S.kicad_pcb) et [ADR-050 accepté](ADR.md). Deux couches, 264 vias. ERC et DRC vierges, parité et placement contrôlés. Bande arrière de 2 mm rétablie, référence continue au centre de U4, prise R31 corrigée. Points de vigilance conservés après validation, surtout cuivre thermique, transitions CC, programmation et BOOT1. Aucun blocage de vérification sur fichier.

**Références C6.** [Rapport C](reports/C.md), [assemblage et études](reports/C.pdf), [projet](kicad/li-charger-1S.kicad_pro), [profil](kicad/rules/JLCPCB-2L-1oz.kicad_dru), [dessus](images/C-dessus.png), [dessous](images/C-dessous.png), [3D](images/C-3D.png). Pour retrouver la carte non routée de C6, utiliser `9ce5e6c`.

**Réserves E8.** Attendre une autorisation distincte avant tout envoi fournisseur ou achat. Avant commande, confirmer avec JLCPCB les vias près de Q13–16, les ponts de masque et la finition QFN. En cas de refus, soumettre le point avant tout changement. Aucun devis réel. Le kit inventorié ne couvre pas les quantités E8. Firmware absent du dépôt, appliquer le brochage B11 et contrôler le reset et la ROM. Préserver les prises Kelvin, TG2 et TG3 sans reprise directe au plan, les réservations User.1 et User.2 et le tactile. Vérifier après toute synchronisation les 14 pastilles propres au PCB. Le DRC ne valide ni les performances électriques ni la thermique. Respecter ADR-037 et 039 à 041 et les essais sur émulateur de B. Aucune fabrication ni cellule réelle.

## Accords des 17 au 22 décembre 2026


- Spécifications initiales et signalisation acceptées, démarrage de la phase A autorisé.
- Cible initiale de 1,35 A révisée à 1,5 A nominal affiché, dans les limites du BQ24074.
- PH direct selon photo, sans contact supplémentaire. Réponse initiale sur le faisceau retirée. Changement en OFF et remise à 100 mA sur ON → OFF acceptés.
- Composants économiques sans plafond fixé. Seule l’extraction locale de Ngspice dans /tmp a été autorisée.
- Format commun BOM et stock, règles de concision, simulations exceptionnelles et tri des fichiers demandés. Aucun passage au schéma.
- Simplification acceptée pour les batteries protégées uniquement. Le PCB conserve la protection contre l’inversion et les courts-circuits des sorties. Aucun accord de fin de phase.
- Choix demandé du comparateur et du NMOS sur le retour. Aucun accord de fin de phase.

- 18 décembre 2026, détection CC par ADC et démarrage limité demandés. Nouvelle revue A requise.
- 18 décembre 2026, passage au LDO demandé. Seuil de reset proposé à 2,79 V sur VLOG. Nouvelle revue A requise.
- 18 décembre 2026, accord sur les quatre simplifications de la revue e01221c. Aucun accord de fin de phase.
- 18 décembre 2026, accord sur la mesure du courant et la calibration uniquement.
- 18 décembre 2026, suppression de dix circuits intégrés, commande directe, surveillance TS et sorties MOSFET avec PTC. Pilote LED et comparateur de polarité conservés.
- 18 décembre 2026, pont diviseur demandé pour la tension batterie. Phase A non validée.
- 18 décembre 2026, condensateurs BAT et OUT en 0603 demandés. Deux 10 µF par rail, capacité effective et équivalence du kit à confirmer.
- 18 décembre 2026, MSS22D18 CMS à levier de 2 mm accepté pour les trois commandes. Plan du lot et essai de coupure avant fermeture en attente (ADR-029).
- 18 décembre 2026, protection ESD USB-C confirmée sur CC1 et CC2 uniquement (§3). Conserver la BOM, y compris le MOSFET de retour. La graduation 1 500 mA est approximative (ADR-005).
- 18 décembre 2026, mesure différentielle OPA2 acceptée. Deux 30 kΩ ajoutées par carte, aucune nouvelle référence. Précision et injections à vérifier.
- 18 décembre 2026, ajout accepté d’une 10 kΩ dédiée à BOOT0, rappel CAY16 conservé sur BOOT1. Revue A en attente.
- 18 décembre 2026, phase A validée sur `9cac176`. La validation couvre les choix d’architecture et de composants. Les essais matériels restent à faire.

- 18 décembre 2026, pause pour revoir le calcul SYS puis demande explicite de réaliser le schéma B. Aucun changement d’architecture ni acceptation des risques.
- 18 décembre 2026, plan coté du MSS22D18 fourni. Maintien explicite du montage SYS 350 mA jusqu’aux essais, sans garantie de tenue en défaut.

- 18 décembre 2026, modifications B2 de `7ade5ee` acceptées sauf le changement de connecteur USB-C J1. La phase B reste en attente.

- 18 décembre 2026, choix du HRO TYPE-C-31-M-12 et mise à jour de la BOM et du schéma autorisés. Lot de 20 repéré, aucune commande.

- 19 décembre 2026, règles permanentes de schéma hiérarchique, vérification, dimensionnement et sécurité demandées et appliquées à la revue B4. Aucun changement électrique autorisé.

- 19 décembre 2026, application de la revue experte de B4 au schéma et aux douze sections de la fiche B. Les blocages électriques restent ouverts.

- 19 décembre 2026, compacité fonctionnelle demandée en B3 et revue des espacements en B11. Application graphique à B6 sans nouvelle décision électrique.

- 19 décembre 2026, maintien des résistances CC1, CC2 et TS accepté (ADR-039). B7 modifie uniquement les annotations et la documentation.

- 19 décembre 2026, câblage PC15 accepté (ADR-040). Aucune protection supplémentaire contre une erreur de configuration.

- 19 décembre 2026, maintien de U3, Q9 et Q10 accepté (ADR-041). B8 actualise les annotations sans changement électrique.

- 19 décembre 2026, le maintien des diviseurs CC et TS est confirmé pour le prototype. Le contrôle hors alimentation relève des essais et ne bloque plus la revue de B8.

- 19 décembre 2026, validation explicite de la phase B sur `68f2c05`. La revue D1 porte sur le routage ajouté depuis cet accord. Copie vérifiée de 23 symboles et 20 empreintes dans [la bibliothèque commune](../../libraries/), fichiers locaux conservés.

- 19 décembre 2026, [ADR-042](ADR.md) accepté pour J1, E1–5, JTP1–6 et TP1–24. Les 36 champs Footprint ont été synchronisés, les 128 réseaux et la BOM sont inchangés.

- 19 décembre 2026, C1 refusé. Adaptation des 24 points de multimètre et nouvelles consignes de placement demandées explicitement ([ADR-043](ADR.md)). C2 soumis à revue.
- 19 décembre 2026, revue C2 sans accord. Demande de correction ciblée de la puissance, du chemin thermique, des références de mesure et d’étude des sorties LED. C3 en attente ([ADR-045 et 046](ADR.md)).

- 19 décembre 2026, permutation de la page 9 de C3 demandée explicitement. B9 et C4 soumis à revue.
- 19 décembre 2026, validation explicite de la correspondance LED de A/B9 et du placement C4 sur `a4ae8bf` (ADR-045 et 046).

- 20 décembre 2026, reprise de la demande de substitution en 0603. Les choix LED de B9/C4 restent inchangés. A/B10 et C5 en revue ([ADR-047](ADR.md)).

- 20 décembre 2026, validation explicite A/B10 et C5 sur `cfc6bc1` avec ADR-047.
- 20 décembre 2026, application demandée des quatre changements d’ADR-048. Validation explicite de A/B11, C6 et ADR-048 sur `9ce5e6c`.
- 21 décembre 2026, reprise D2 demandée après critique de D1. Priorité aux deux couches, placement C6 conservé. Validation explicite de D2 et de l’ADR-050 sur `5aee966`. Les précisions demandées dans les fiches C et D ne modifient pas le routage.

- 21 décembre 2026, phase E demandée sur D2 validée. Dossier E1 en revue, aucune autorisation de commande.

- 22 décembre 2026, complément documentaire demandé en E2 puis regroupement des documents humains dans un seul PDF en E3. En E4, PDF dans reports/ et Gerbers non compressés. Accord en attente, aucun envoi fournisseur.

- 22 décembre 2026, compléments demandés après revue E4. Validation documentaire explicite de la phase E sur `dc3376f`. Les 13 empreintes SHA256 concordent. Firmware et essais en attente, aucune commande autorisée.

- 22 décembre 2026, migration demandée depuis `4762d07` vers [kicad/](kicad/). Ouvrir [le projet](kicad/li-charger-1S.kicad_pro) avec ses huit [sous-feuilles](kicad/sheets/). Les validations A à E sont conservées. Voir [les contrôles de migration](reports/E.md#migration-des-fichiers-kicad).

- 22 décembre 2026, accord sur le recto de `c17fc03` uniquement. Les versos A à C laissent trop de contacts sans rôle graphique. Nouvelles propositions D et E en attente.
- 22 décembre 2026, choix explicite du verso E « Le printemps électrique » sur `4b54983`. Intégration avec le recto accepté. Revue de finition demandée après validation E pour les projets futurs. Aucune autorisation de commande.

- 22 décembre 2026, ajout demandé du dépôt GitHub et du SHA de référence au verso et dans la fiche E. E7 remplace E6 en revue, sans autorisation de commande.

- 22 décembre 2026, validation explicite du dossier E7 sur `138213e`, sérigraphies et signature comprises. Les 13 empreintes SHA256 concordent. Réserves fournisseur et essais matériels maintenus.
- 22 décembre 2026, risque de court-circuit SYS accepté pour le montage actuel (ADR-037). Qualification sur émulateur maintenue. Voir le [rectificatif du rapport E](reports/E.md#rectificatif-des-trois-espacements) pour la page 2 du PDF E7.
- 22 décembre 2026, maintien des espacements, des vias couverts en place et du HASL sans plomb ([ADR-051](ADR.md)). Aucun changement du PCB ou des exports E7.
- 22 décembre 2026, E8 demandée sur la base E7 validée. Pochoir recto ajouté, dix fichiers vérifiés dans le ZIP. PCB inchangé. Lot E8 validé explicitement sur `1097c54`, 15 empreintes SHA256 vérifiées.
- 22 décembre 2026, A12 écartée et A13 approuvée sur `90b65e6`. Cinq PCB, deux ou trois montages de 142 pièces et une sonde externe par carte.
- 22 décembre 2026, B12 approuvée sur `a03308e`. Accord consigné avant reprise du placement C7.

[Illustration de phase A](images/A.png) à titre indicatif uniquement. Pour le schéma et le placement, se référer aux documents techniques validés.
