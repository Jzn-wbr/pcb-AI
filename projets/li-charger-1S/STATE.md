# Li-CHARGER 1S — 18 décembre 2026

**Phase A · IN_PROGRESS.** Aucune phase validée. Dernière base Git des spécifications approuvées, `1ef5e5d`. Les propositions ultérieures restent à examiner.

[Rapport](reports/A.md) · [BOM](BOM.csv) · [Décisions](ADR.md)

Révision `593b8d1` non validée. Accord limité à la mesure du courant par OPA1 et à sa calibration UART (ADR-024). BOM provisoire de 127 pièces et 57 références. Vérifier la dérive du zéro et de VREFINT, puis poursuivre la réduction des circuits auxiliaires et le passage à ±1 % sur les autres blocs. Compléter les [points ouverts du rapport A](reports/A.md#points-ouverts-avant-transmission-à-la-phase-b) et vérifier la correspondance entre exigences, BOM et câblage avant une nouvelle revue A. Aucun passage en B sans validation.

Offres AliExpress non garanties. En B, contrôler le démarrage et la grille sur batterie faible, la coupure de CE sur reset, le repli USB sous 60 ms, l’appel USB et la mesure de VDDA. Essais sur émulateur avant toute batterie. Aucune simulation relancée.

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
