# Workspace PCB — V4

## Démarrage
Depuis la racine du workspace :
```bash
cp -r projets/_template projets/mon-pcb
nano STOCK.csv
nano projets/mon-pcb/SPEC.md
tmux new -s pcb
codex --sandbox workspace-write
```
Installer au préalable Codex, KiCad CLI récent, Python, tmux, Git et les outils de rendu nécessaires. Vérifier les versions. Autoriser le réseau selon les besoins sans désactiver le sandbox par défaut.

Dans Codex, demander « Travaille sur projets/mon-pcb. Reprends la phase courante et arrête-toi à chaque revue pour me demander mon accord. »

Détacher tmux : Ctrl+B puis D. Revenir : `tmux attach -t pcb`. Codex peut travailler pendant la déconnexion, mais attendra ton accord à la revue.

## Règles de fabrication
Codex récupère le profil DRC JLCPCB approprié avant le routage, le compare aux capacités officielles et vérifie son activation dans KiCad. À défaut de fichier officiel importable, il utilise le profil communautaire kicad-druid vérifié. Les profils originaux sont archivés dans `kicad/rules/`. Le modèle laisse les largeurs à définir selon le projet. Les contraintes électriques propres au circuit restent nécessaires.

## Validations dans le chat
| Phase | À inspecter |
|---|---|
| A | Architecture, composants, stock, prix et calculs |
| B | Schéma, alimentation, ERC |
| C | Placement, mécanique, antenne, rendus 3D |
| D | Routage couche par couche, pistes, masse, vias, DRC |
| E | Gerbers avec couches de pâte, Gerber.zip, BOM, STEP, paramètres de fabrication et essais |

À chaque revue, réponds simplement « OK, passe à la suite » si tout te convient. Sinon indique ce que tu souhaites changer, sans format imposé. Codex enregistre l'accord dans STATE.md et actualise ADR.md. Aucun fichier d'approbation à remplir. Ne pas utiliser `codex exec` pour ce dialogue interactif.

Si le contexte devient trop important, demander à Codex de sauvegarder l'état puis quitter et relancer Codex dans une nouvelle session. Il reprend à partir des fichiers ; si une revue est en attente, il te la présente de nouveau avant de demander ton accord.

## Fichiers
Modifier [AGENTS.md](AGENTS.md) pour les règles communes et le fichier correspondant dans [agents/](agents/) pour une phase précise. Par exemple, en phase A, Codex lit les règles communes et [agents/A.md](agents/A.md). La phase active est indiquée dans `STATE.md`.

`STOCK.csv` recense les composants. Chaque projet possède un cahier des charges `SPEC.md`, un suivi `STATE.md` et un journal des décisions `ADR.md`. La nomenclature `BOM.csv` complète ces trois fichiers. Copier [le modèle](projets/_template/) avant de commencer.

### Où ouvrir un projet

Ouvrir `projets/<nom>/kicad/<nom>.kicad_pro` dans KiCad. Pour Li-CHARGER, ouvrir [li-charger-1S.kicad_pro](projets/li-charger-1S/kicad/li-charger-1S.kicad_pro). Pour transférer la conception, copier tout le dossier `kicad/`. Pour transmettre aussi l’historique des décisions et les livrables, conserver tout le dossier du projet.

```text
projets/<nom>/
├── SPEC.md, STATE.md, ADR.md, BOM.csv
├── kicad/
│   ├── <nom>.kicad_pro, <nom>.kicad_sch, <nom>.kicad_pcb, <nom>.kicad_dru
│   ├── sym-lib-table, fp-lib-table
│   ├── sheets/
│   ├── libs/
│   │   ├── symbols/
│   │   ├── footprints/
│   │   └── 3d/
│   └── rules/
├── fabrication/
│   ├── Gerbers/
│   └── Gerber.zip
├── reports/
├── images/
├── sources/
└── simulations/
```

Les fichiers KiCad sont créés au fil des phases. Les fichiers `.gitkeep` préservent les dossiers vides du modèle. La phase E livre le dossier `Gerbers/` et son archive `Gerber.zip` avec les couches de pâte des faces concernées. Les sauvegardes automatiques de KiCad restent locales dans `kicad/<nom>-backups/`. La [bibliothèque commune](libraries/) reste à la racine du dépôt. Pour les contrôles et les exports, privilégier les outils natifs de KiCad selon les [règles communes](AGENTS.md#outils-et-bibliothèques).

Les validations sont des instructions, pas un verrou logiciel. Le workflow n'a pas été testé de bout en bout sur Debian. Aucun achat automatique.
