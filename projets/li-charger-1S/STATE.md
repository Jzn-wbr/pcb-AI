# Li-CHARGER 1S — 19 décembre 2026

**Phase C · IN_PROGRESS — placement à démarrer en session neuve.** Phase B validée le 19 décembre 2026 sur la révision `68f2c05` (schéma B8 `633508d`). A validée sur `9cac176`, [SPEC](SPEC.md) `da2bb06`. Décisions ADR-039 à 041 conservées. Aucun essai physique. La fabrication et les essais sur cellule réelle restent hors de cette validation.

**Livrables.** [Projet](li-charger-1S.kicad_pro), [schéma](li-charger-1S.kicad_sch), [PDF](reports/B.pdf), [image](images/B.png), [ERC](reports/ERC.rpt), [rapport B](reports/B.md), [BOM](BOM.csv), [brochage](reports/MCU.csv), [plan MSS22D18](images/MSS22D18.avif). 49 références, 131 pièces montées et une sonde. Lire le [rapport A](reports/A.md) avec les décisions [ADR-033 à 041](ADR.md).

**Prochaine action.** Reprendre avec la [fiche C](../../agents/C.md), [SPEC](SPEC.md) et le [rapport B](reports/B.md). Créer le PCB et vérifier le profil DRC avant le placement. Réserver les électrodes E1 à E5 sous masque, contrôler les ancrages de [J1](sources/TYPE-C-31-M-12.pdf), le sens des commandes, la polarité de J5 et les prises Kelvin. Préserver le schéma et la BOM validés. Avant cellule réelle, conserver les contrôles sur émulateur du rapport B, notamment les entrées ADC, CE, Q9, l’inversion, les pointes SYS et le retour USB. Revoir A si la tenue ne peut pas être démontrée.

## Accords des 17 au 19 décembre 2026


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

- 19 décembre 2026, validation explicite de la phase B sur `68f2c05`, sans écart depuis la revue. Copie vérifiée de 23 symboles et 20 empreintes dans [la bibliothèque commune](../../libraries/), fichiers locaux conservés.

[Illustration de phase A](images/A.png) à titre indicatif uniquement. Pour le schéma et le placement, se référer aux documents techniques validés.
