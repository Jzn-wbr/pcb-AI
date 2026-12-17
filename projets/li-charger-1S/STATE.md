# État du projet — géré uniquement par Codex

- Phase A — Architecture et composants, NOT_STARTED.
- 2026-12-17 — Cadrage mis à jour dans SPEC.md et images/concept-pcb.png. Illustration indicative uniquement.
- 2026-12-17 — Batterie seule avec affichage actif, mesure bidirectionnelle, verrouillage en ON et retour à 100 mA au débranchement USB. Signalisation validée et réarmement proposé dans SPEC.md.
- 2026-12-17 — Cadrage SPEC.md précisé pour la sérigraphie des sorties, le MCU UART hors ESP32 et les essais de protection.
- 2026-12-17 — Vérification de la cellule et choix du courant à la charge de l’utilisateur, sans identification automatique.
- 2026-12-17 — Réglage tactile quasi continu, affichage approximatif à 100 mA près en I-SET. Pas électronique à définir en A.
- 2026-12-17 — Illustration images/concept-pcb.png actualisée (UART, I-REAL, 34 LED). Calibres de sortie à définir en A.
- 2026-12-17 — SPEC.md §§ 2 et 7 complétés pour le placement prioritaire du curseur, le routage tactile et les essais sur prototype.
- Prochaine action : étudier en A le MCU, la commande sûre ISET, la détection des états, les protections et les budgets USB et thermique.
- Aucun livrable de phase ni manifeste à ce stade.

## Accords humains enregistrés par Codex
- 2026-12-17 — Signalisation validée explicitement en cadrage. PWR fixe sous USB valide, clignotement lent sur batterie seule. En I-REAL, barre fixe en charge et pulsée en décharge.
Aucune phase validée.
