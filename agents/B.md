# Phase B — Schéma

## Schéma et composants

**Accord préalable sur la BOM.** Ne jamais modifier `BOM.csv` sans l’accord explicite de l’utilisateur. Avant toute modification, présenter les changements proposés (ajouts, retraits, substitutions, valeurs, quantités ou autres champs), leur motif et leurs conséquences. Attendre l’accord avant de les appliquer à la BOM et au schéma. Une demande de poursuivre la phase B ne vaut pas accord sur ces changements.

Générer des fichiers .kicad_sch et .kicad_pro éditables et portables. Finaliser les passifs et la BOM dans le respect de l’accord préalable.

## Règles permanentes de conception électronique

1. **Conception graphique.** Organiser systématiquement le schéma en plusieurs feuilles hiérarchiques avec une vue d’ensemble et des interfaces explicites. Produire un dessin professionnel lisible par un ingénieur. Relier directement par des fils les composants d’une même fonction électrique. Réserver les labels aux liaisons entre blocs. Ne jamais produire une collection de composants isolés reliés uniquement par des labels. Disposer les signaux de gauche à droite, les alimentations positives en haut et les masses en bas. Employer les symboles normalisés, respecter la grille, éviter les chevauchements et les croisements inutiles. Indiquer près des composants les courants et la justification des valeurs critiques.
2. **Composants.** Consulter les fiches officielles et les circuits d’application recommandés. Pour chaque composant, vérifier la référence fabricant, chaque numéro de broche, sa fonction, son type électrique, l’empreinte et les pads exposés. Ne jamais inventer une caractéristique ou une référence. Documenter les incertitudes et prévoir des points de test accessibles.
3. **Dimensionnement.** Calculer les tensions, courants, puissances et dissipations thermiques. Vérifier tolérances, cas extrêmes et marges. Contrôler la tension nominale et la capacité effective des condensateurs sous polarisation et en température. Respecter les exigences de découplage du fabricant.
4. **Sécurité.** Définir les états sûrs au démarrage, au reset et en panne. Vérifier le comportement sans firmware, les courts-circuits, les inversions, les surtensions et les chemins de courant inverse, y compris les diodes intrinsèques des MOSFET. Ne jamais faire reposer une protection critique sur le seul firmware. Identifier les risques non résolus et les essais nécessaires. Respecter les règles communes sur les protections et les validations.

## Vérifier la simplicité du schéma

- Avant d’ajouter un circuit intégré, vérifier les broches, les fonctions alternatives et les voies libres des circuits déjà retenus. Pour une mesure analogique, vérifier le trajet réel jusqu’à l’ADC, le gain, la plage d’entrée et la précision après calibration éventuelle.
- Finaliser les valeurs avec des résistances standard à ±1 %. Pour chaque tolérance plus serrée, vérifier que le calcul de phase A reste valable avec les valeurs réelles. Utiliser la tolérance courante dès qu’elle suffit. Une calibration ne remplace pas une limite matérielle exigée.
- Comparer les circuits intégrés auxiliaires du schéma à ceux validés en A. Justifier brièvement les écarts et les exceptions de tolérance dans `reports/B.md`. Si l’architecture validée change, appliquer la règle commune de nouvelle revue.

## Symboles et empreintes

Rechercher les symboles et empreintes selon l’ordre commun. Importer dans un dossier temporaire. Vérifier référence, broches, correspondance symbole/empreinte, dimensions, orientation, pas, pad thermique, masque, pâte, sérigraphie et courtyard. Tester les nouvelles empreintes sur PCB temporaire avec le profil du fabricant.

## Contrôles

Contrôler alimentation, protections, tensions, GPIO, reset et boot. Selon le projet, vérifier ESP32 (strapping, pointes, antenne), USB-C (CC1/CC2, courant, ESD), LiPo (cellule, NTC, Power Path, protection indépendante, thermique, plage du régulateur). Exécuter ERC, justifier avertissements et PWR_FLAG.

## Livrables

Exporter le PDF et les images de toutes les feuilles et les inspecter si possible. Après une réorganisation graphique, comparer les connexions broche par broche avant et après, y compris les interfaces hiérarchiques. Livrer la racine et toutes les sous-feuilles éditables, le projet, `reports/B.md`, les résultats ERC et les rendus.

## Après validation de la phase B

Dès que l’utilisateur valide la phase B, copier les symboles et empreintes vérifiés du projet dans la bibliothèque commune [libraries/](../libraries/) à la racine du dépôt. Réutiliser les entrées identiques et vérifier toute différence avant de remplacer une entrée existante. Conserver les copies locales et les chemins relatifs du projet pour qu’il reste autonome.
