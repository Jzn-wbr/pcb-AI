# Scripts communs

Depuis la racine du workspace, remplacer `carte.kicad_pcb` et les chemins d'exemple par ceux du projet.
Les cinq scripts utilisent UV et lisent le format KiCad 9 sans importer `pcbnew`.
Les rapports JSON vont sur la sortie standard et chaque script accepte `--help`.
Un code de sortie non nul indique une anomalie à examiner ou un échec d'exécution.

## inspect_pcb.py

Affiche en JSON les couches, empreintes, pads, pistes par largeur, vias, zones et exclusions.
Ajouter `--details` pour obtenir les placements en millimètres, les angles en degrés et les réseaux par composant.
Le décompte inclut les réseaux nommés des broches volontairement non connectées.
Cet inventaire ne vérifie pas la continuité électrique.

```sh
uv run python src/inspect_pcb.py carte.kicad_pcb --details
```

## validate_pcb.py

Contrôle les pistes, vias traversants et remplissages enregistrés, puis lance le DRC KiCad avec parité du schéma.
Placer le schéma, le projet et les règles personnalisées sous le même nom de base que le PCB.
Ajouter `--reference sauvegarde/carte.kicad_pcb` pour comparer les réglages, classes de nets, couches, empilage et SHA256 des règles à une copie validée.
Les avertissements sont signalés et la présence de polygones remplis ne garantit ni leur actualité ni la qualité des retours de courant.

```sh
uv run python src/validate_pcb.py carte.kicad_pcb
```

## export_views.py

Indiquer un nouveau dossier pour exporter chaque cuivre en PDF et PNG avec KiCad CLI et `pdftoppm`.
Les PNG cuivre partagent un cadrage commun et sont tous vus du dessus.
Les trois rendus 3D montrent le dessus, le dessous vu de dessous et une perspective.
Un rendu réussi peut contenir des composants sans modèle 3D.

```sh
uv run python src/export_views.py carte.kicad_pcb rapports/vues
```

## check_portability.py

Parcourt les feuilles du schéma, les tables locales, les références de symboles, les empreintes et les modèles du PCB.
Signale les chemins absolus, fichiers manquants et dépendances extérieures au dossier du projet, y compris les bibliothèques système.
Répéter `--no-model TP1` avec chaque référence volontairement dépourvue de corps 3D.
Cet audit statique ne vérifie ni les dimensions des modèles ni l'ouverture sur un autre ordinateur.

```sh
uv run python src/check_portability.py carte.kicad_pcb --no-model TP1
```

## check_fabrication.py

Compare un ZIP plat ou dossier dédié à un réexport KiCad 9 sans X2, avec extensions Protel, origine absolue et Excellon métrique PTH et NPTH séparés.
Le paramètre `--paste` accepte `front` par défaut, `back`, `both` ou `none` selon les couches de pâte attendues.
Le script compare les perçages par diamètre au PCB puis, si les fichiers concordent, génère les vues Gerbv et une superposition dans un nouveau dossier.
Les autres options d'export peuvent produire des écarts et tout diagnostic Gerbv, même sur une sérigraphie vide, demande une revue visuelle.

```sh
uv run python src/check_fabrication.py carte.kicad_pcb fabrication.zip rapports/gerbv --paste front
```
