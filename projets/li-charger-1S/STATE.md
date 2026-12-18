# Li-CHARGER 1S — 18 décembre 2026

**Phase B · BLOCKED.** Base `da2bb06` du 18 décembre 2026. Phase A validée sur `9cac176`. Schéma réalisé à la demande de l’utilisateur. Revue de fin de phase et passage en C en attente.

**Livrables.** [Projet](li-charger-1S.kicad_pro), [schéma](li-charger-1S.kicad_sch), [PDF](reports/B.pdf), [image](images/B.png), [ERC](reports/ERC.rpt), [rapport B](reports/B.md), [BOM](BOM.csv) avec 130 pièces montées et une sonde. Lire [SPEC](SPEC.md), [rapport A](reports/A.md), [brochage](reports/MCU.csv) et [ADR](ADR.md). Les modifications de découplage sont proposées en ADR-033.

**Prochaine action.** Obtenir le plan CMS coté du MSS22D18 et vérifier les communs, puis lever l’écart trou–cuivre de J1 et les réserves électriques du [rapport B](reports/B.md) avant validation. Sans justification de tenue SYS, réexaminer ADR-027 en A sur accord explicite. Aucun essai sur cellule réelle.

## Accords des 17 et 18 décembre 2026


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

[Illustration de phase A](images/A.png) à titre indicatif uniquement. Pour le schéma et le placement, se référer aux documents techniques validés.
