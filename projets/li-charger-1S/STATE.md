# Li-CHARGER 1S — 18 décembre 2026

**Phase A · IN_PROGRESS.** Aucune phase validée. Dernière base Git des spécifications approuvées, `1ef5e5d`. Les propositions ultérieures restent à examiner.

[Rapport](reports/A.md) · [BOM](BOM.csv) · [Décisions](ADR.md)

Base de travail `a60bf0f`. Révision `593b8d1` non validée. Simplifications demandées intégrées (ADR-025 à 027). Mesure différentielle par OPA2 sur PA4 (ADR-030). BOM provisoire de 128 pièces et 47 références. Voir les [points ouverts du rapport A](reports/A.md#points-ouverts-avant-transmission-à-la-phase-b). Avant la revue A, confirmer la mesure PH en OFF sous USB, TS avec CE inactif, le comportement des sorties en défaut, les entrées CC hors tension et la commande à tension basse. Aucun passage en B sans validation.

Offres AliExpress non garanties. Essais sur émulateur avant toute batterie. Aucune simulation relancée.

Batteries 1S protégées obligatoires selon SPEC.md §6. Le circuit de test historique précède cette modification.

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
