# Li-CHARGER 1S — 18 décembre 2026

**Phase A · WAITING_APPROVAL.** Revue de conception en attente. Correction de la revue `eb70a09` pour les rappels de démarrage (ADR-032). Aucun accord de passage en B enregistré.

**Reprise en contexte vierge.** Lire [SPEC.md](SPEC.md), [rapport A](reports/A.md), [BOM](BOM.csv) et [brochage](reports/MCU.csv). Les [décisions](ADR.md) incluent les anciennes variantes. 47 références et 129 pièces par carte. BOOT0 et PB2/BOOT1 ont chacun un rappel de 10 kΩ à GND.

**Prochaine action.** Présenter la revue A si l’accord manque. Après validation explicite de cette révision et contrôle des écarts Git, consigner l’accord puis ouvrir la phase B selon les consignes de la racine. Vérifier en priorité [les limites électriques et les contrôles transmis](reports/A.md#vérifications-à-transmettre). Les protections en défaut, la tenue thermique et le fonctionnement sur batterie faible restent à qualifier. Offres AliExpress non garanties. Essais sur émulateur limité avant toute batterie 1S protégée. Aucune simulation relancée.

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
