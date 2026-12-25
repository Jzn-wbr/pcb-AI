![pcb-AI — Du prompt au circuit imprimé](docs/readme/pcb-ai.jpg)

# Décris ta carte. Codex la conçoit dans KiCad.

Tu fixes les exigences dans [SPEC.md](projets/li-charger-1S/SPEC.md). Codex applique les [règles de conception](AGENTS.md), exécute les contrôles et documente chaque phase. **Tu valides chaque phase avant de passer à la suivante.**

[**Démarrer**](#démarrer) · [Ouvrir le projet KiCad](projets/li-charger-1S/kicad/) · [Voir le dossier de fabrication](projets/li-charger-1S/fabrication/)

## Li-CHARGER 1S · Conception KiCad 100 % IA

Chargeur USB-C à commande tactile · 98 × 96 mm · 2 couches

**[A · Architecture](#a--architecture) → [B · Schéma](#b--schéma) → [C · Placement](#c--placement) → [D · Routage](#d--routage) → [E · Fabrication](#e--fabrication)**

## A · Architecture

[![Architecture simplifiée du chargeur, de l’entrée USB-C à la batterie, avec commande tactile et affichage LED](docs/readme/architecture.svg)](projets/li-charger-1S/reports/A.md)

Priorité au [stock personnel](STOCK.csv). La [BOM](projets/li-charger-1S/BOM.csv) regroupe quantités, coûts estimés et recherches AliExpress.

## B · Schéma

[![Schéma KiCad complet de la page 3 — Charge linéaire et partage de puissance autour du BQ24074](docs/readme/schema.png)](projets/li-charger-1S/reports/B.pdf#page=3)

[Schéma complet](projets/li-charger-1S/reports/B.pdf) · [Contrôle électrique](projets/li-charger-1S/reports/ERC.rpt) · [Bibliothèque commune de symboles, empreintes et modèles 3D](libraries/)

## C · Placement

| Plan d’implantation | Rendu KiCad |
| :---: | :---: |
| [<img src="docs/readme/placement.png" width="480" alt="Implantation des composants">](projets/li-charger-1S/reports/C.pdf) | [<img src="docs/readme/montage.jpg" width="480" alt="Chargeur avec double affichage LED et curseur tactile">](projets/li-charger-1S/kicad/) |

> « Aligne l’USB-C sur le boîtier. Garde les fixations et montre-moi la vue 3D avant de poursuivre. »

## D · Routage

| Des connexions aux pistes | Cuivre du recto |
| :---: | :---: |
| [<img src="docs/readme/routage.gif" width="480" alt="Du placement aux pistes de cuivre">](projets/li-charger-1S/reports/C.pdf#page=2) | [<img src="docs/readme/cuivre.png" width="480" alt="Pistes et plans de cuivre du recto">](projets/li-charger-1S/reports/D.pdf#page=4) |

[11 vues du routage](projets/li-charger-1S/reports/D.pdf) · [0 violation DRC · 0 pastille non connectée](projets/li-charger-1S/reports/DRC.rpt)

## E · Fabrication

[![Du cuivre aux Gerbers, recto et verso](docs/readme/couches.gif)](projets/li-charger-1S/reports/E.pdf)

[Recto](docs/readme/face-0.jpg) · [Verso](docs/readme/face-1.jpg) · [Gerber.zip](projets/li-charger-1S/fabrication/Gerber.zip) · [Paramètres JLCPCB](projets/li-charger-1S/reports/E.md)

### JLCPCB · 5 circuits nus à 1,87 € en promotion

**10,91 € avec pochoir, port estimé et remises.** Hors composants et assemblage.

[![Panier JLCPCB pour cinq circuits nus et un pochoir](docs/readme/panier.png)](https://jlcpcb.com/)

> **Prototype numérique.** [Commande en attente](projets/li-charger-1S/STATE.md). Firmware et essais matériels à réaliser. Aucune cellule réelle avant validation des protections.

## Démarrer

Depuis la racine du dépôt avec Codex CLI ou Claude Code, KiCad, Git, Python et uv installés.

```bash
cp -r projets/_template projets/ma-carte
codex --sandbox workspace-write
```

Avec Claude Code 2.1.277 ou plus récent, remplace la dernière commande par `claude`. `AGENTS.md` est lu automatiquement, sans `CLAUDE.md`.

> Dans `projets/ma-carte`, définis avec moi une carte USB-C à quatre entrées analogiques 0–3,3 V, sur deux couches, au format 60 × 40 mm. Fais-moi valider `SPEC.md`, puis chaque phase.

## Licence

Les créations originales de pcb-AI sont placées sous [CC0 1.0](LICENSE). Tu peux les copier, les modifier et les commercialiser sans attribution obligatoire.

Les ressources tierces restent soumises à leurs propres conditions, notamment les [bibliothèques KiCad](libraries/), les [modèles 3D](projets/li-charger-1S/reports/C.md), les images et le [profil de fabrication](projets/li-charger-1S/kicad/rules/LICENSE).
