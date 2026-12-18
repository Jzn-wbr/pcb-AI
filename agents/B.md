# Phase B — Schéma

## Schéma et composants

Finaliser les passifs et la BOM. Vérifier broches, symboles, empreintes, pads exposés et découplages. Générer .kicad_sch et .kicad_pro éditables avec blocs lisibles, nets clairs, courants et justifications des valeurs critiques près des composants.

## Symboles et empreintes

Rechercher les symboles et empreintes selon l’ordre commun. Importer dans un dossier temporaire. Vérifier référence, broches, correspondance symbole/empreinte, dimensions, orientation, pas, pad thermique, masque, pâte, sérigraphie et courtyard. Tester les nouvelles empreintes sur PCB temporaire avec le profil du fabricant.

## Contrôles

Contrôler alimentation, protections, tensions, GPIO, reset et boot. Selon le projet, vérifier ESP32 (strapping, pointes, antenne), USB-C (CC1/CC2, courant, ESD), LiPo (cellule, NTC, Power Path, protection indépendante, thermique, plage du régulateur). Exécuter ERC, justifier avertissements et PWR_FLAG.

## Livrables

Exporter le PDF et les images, puis les inspecter si possible. Livrer le schéma éditable, le projet, `reports/B.md`, les résultats ERC et les rendus.
