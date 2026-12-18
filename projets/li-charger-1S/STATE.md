# Li-CHARGER 1S — 18 décembre 2026

**Phase A · WAITING_APPROVAL.** Aucune phase validée. Dernière base Git des spécifications approuvées, `1ef5e5d`. Les propositions ultérieures restent à examiner.

[Rapport](reports/A.md) · [BOM](BOM.csv) · [Décisions](ADR.md)

Revue A du 18 décembre 2026. Base d5adb7b de 136 pièces inchangée. Quatre simplifications proposées dans reports/A.md (environ 125 pièces). Attendre le choix avant modification de la BOM et nouvelle revue A. Le LDO AP2112K remplace le convertisseur de la révision c10a41d. Attendre l’accord explicite avant B. Propositions ADR-019, 021 et 022. Offres AliExpress non garanties. En B, contrôler le démarrage sur batterie faible, le seuil de reset, la séquence de grille, les fuites en inversion, les contacts NTC, le démarrage à 100 mA, le repli USB sous 60 ms et le remappage GPIO. Essais sur émulateur avant toute batterie. Aucune simulation relancée.

Batteries 1S protégées obligatoires selon SPEC.md §6. Le circuit de test historique précède cette modification.

## Accords du 17 décembre 2026

- Spécifications initiales et signalisation acceptées, démarrage de la phase A autorisé.
- Cible initiale de 1,35 A révisée à 1,5 A nominal affiché, dans les limites du BQ24074.
- PH direct selon photo, sans contact supplémentaire. Réponse initiale sur le faisceau retirée. Changement en OFF et remise à 100 mA sur ON → OFF acceptés.
- Composants économiques sans plafond fixé. Seule l’extraction locale de Ngspice dans /tmp a été autorisée.
- Format commun BOM et stock, règles de concision, simulations exceptionnelles et tri des fichiers demandés. Aucun passage au schéma.
- Simplification acceptée pour les batteries protégées uniquement. Le PCB conserve la protection contre l’inversion et les courts-circuits des sorties. Aucun accord de fin de phase.
- Choix demandé du comparateur et du NMOS sur le retour. Aucun accord de fin de phase.

- 18 décembre 2026, détection CC par ADC et démarrage limité demandés. Nouvelle revue A requise.
- 18 décembre 2026, passage au LDO demandé. Seuil de reset proposé à 2,79 V sur VLOG. Nouvelle revue A requise.
