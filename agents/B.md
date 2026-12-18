# Phase B — Schéma

## Schéma et composants

**Accord préalable sur la BOM.** Ne jamais modifier `BOM.csv` sans l’accord explicite de l’utilisateur. Avant toute modification, présenter les changements proposés (ajouts, retraits, substitutions, valeurs, quantités ou autres champs), leur motif et leurs conséquences. Attendre l’accord avant de les appliquer à la BOM et au schéma. Une demande de poursuivre la phase B ne vaut pas accord sur ces changements.

Finaliser les passifs et la BOM. Vérifier broches, symboles, empreintes, pads exposés et découplages. Générer .kicad_sch et .kicad_pro éditables avec blocs lisibles, nets clairs, courants et justifications des valeurs critiques près des composants.

## Vérifier la simplicité du schéma

- Avant d’ajouter un circuit intégré, vérifier les broches, les fonctions alternatives et les voies libres des circuits déjà retenus. Pour une mesure analogique, vérifier le trajet réel jusqu’à l’ADC, le gain, la plage d’entrée et la précision après calibration éventuelle.
- Finaliser les valeurs avec des résistances standard à ±1 %. Pour chaque tolérance plus serrée, vérifier que le calcul de phase A reste valable avec les valeurs réelles. Utiliser la tolérance courante dès qu’elle suffit. Une calibration ne remplace pas une limite matérielle exigée.
- Comparer les circuits intégrés auxiliaires du schéma à ceux validés en A. Justifier brièvement les écarts et les exceptions de tolérance dans `reports/B.md`. Si l’architecture validée change, appliquer la règle commune de nouvelle revue.

## Symboles et empreintes

Rechercher les symboles et empreintes selon l’ordre commun. Importer dans un dossier temporaire. Vérifier référence, broches, correspondance symbole/empreinte, dimensions, orientation, pas, pad thermique, masque, pâte, sérigraphie et courtyard. Tester les nouvelles empreintes sur PCB temporaire avec le profil du fabricant.

## Contrôles

Contrôler alimentation, protections, tensions, GPIO, reset et boot. Selon le projet, vérifier ESP32 (strapping, pointes, antenne), USB-C (CC1/CC2, courant, ESD), LiPo (cellule, NTC, Power Path, protection indépendante, thermique, plage du régulateur). Exécuter ERC, justifier avertissements et PWR_FLAG.

## Livrables

Exporter le PDF et les images, puis les inspecter si possible. Livrer le schéma éditable, le projet, `reports/B.md`, les résultats ERC et les rendus.

## Après validation de la phase B

Dès que l’utilisateur valide la phase B, copier les symboles et empreintes vérifiés du projet dans la bibliothèque commune [libraries/](../libraries/) à la racine du dépôt. Réutiliser les entrées identiques et vérifier toute différence avant de remplacer une entrée existante. Conserver les copies locales et les chemins relatifs du projet pour qu’il reste autonome.
