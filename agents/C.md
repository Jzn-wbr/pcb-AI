# Phase C — Placement

## PCB et placement

Créer le PCB natif, son contour et son stackup. Respecter le schéma. Prioriser découplage, puissance, RF et connecteurs. Vérifier fixations, hauteurs, accès pogo, brasage, thermique et dégagement antenne toutes couches.

## Profil DRC JLCPCB obligatoire

- Vérifier les [capacités officielles](https://jlcpcb.com/capabilities/pcb-capabilities) du procédé choisi, couches, cuivre, épaisseur, finition, perçages, masque et surcoûts. Préférer un profil officiel importable, sinon comparer [kicad-druid](https://github.com/Cimos/kicad-druid) aux capacités officielles. Ce profil communautaire est non officiel et incomplet.
- Pour 2 couches 1 oz utiliser `JLCPCB/JLCPCB-2L-1oz.kicad_dru`. Pour 4 couches 1 oz externe et 0,5 oz interne utiliser `JLCPCB/JLCPCB.kicad_dru`. Vérifier le stackup. Chercher une variante adaptée pour tout autre procédé.
- Archiver l’original dans `rules/` avec URL, version ou commit, date et SHA256. Copier sous le nom du PCB avec extension .kicad_dru. Aligner les contraintes globales du .kicad_pro. Ne jamais inventer ni affaiblir les limites.
- Vérifier la syntaxe et provoquer une violation sur copie de test pour prouver l’activation. En cas d’impossibilité, signaler le blocage et demander l’accord pour une alternative avant routage.

## Modèles STEP

Rechercher et vérifier les modèles STEP selon l’ordre commun. Importer dans un dossier temporaire. Étendre la recherche à Internet si nécessaire. Contrôler les dimensions, l’orientation et l’intégration de chaque modèle dans un export STEP.

## Livrables

Livrer le PCB placé avec le profil vérifié, les vues dessus, dessous et 3D et `reports/C.md`. Indiquer les connexions restantes et les modèles absents ou approximatifs.
