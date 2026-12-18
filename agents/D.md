# Phase D — Routage programmatique

## Routage

Router soi-même par API, scripts KiCad ou édition structurée. Aucun autorouteur ni Freerouting. Recherche géométrique autorisée. Préserver le placement validé, sinon revenir en C. Traiter par lots alimentation, découplage, boucles de commutation, RF/USB, signaux sensibles, bus, autres nets et masse. Remplir les zones et lancer DRC après chaque lot.

Dimensionner séparément pistes, vias et isolements selon courant, chute de tension, thermique, impédance et antenne. Respecter les minima du procédé et documenter les contrôles complémentaires.

## Vias et zones avec pcbnew

En 9.0.2, vias traversants avec `via.SetWidth(pcbnew.F_Cu, pcbnew.FromMM(diametre_mm))`. Après rechargement vérifier diamètre, perçage, couronne, couches et net. Rejeter toute dimension nulle, négative ou incohérente. Sauvegarder et recharger avant remplissage, garder l’instance ZONE_FILLER vivante, sauvegarder puis vérifier remplissage et connexions.

## Contrôles

Contrôler les retours, la continuité des plans, les impédances et paires différentielles. En quatre couches, préférer un plan GND proche des signaux. Réduire et quantifier vias, changements de couche, longueurs et détours. Justifier les concentrations inhabituelles. Vérifier îlots, géométrie, thermique et parité schéma/PCB. Exiger zéro erreur et zéro connexion manquante. Justifier les avertissements.

## Livrables

Livrer le PCB routé, `reports/D.md` avec largeurs et vias, les résultats DRC et les rendus inspectés par couche cuivre, composites, masque, sérigraphie et 3D dessus, dessous et perspective. Préciser l’orientation du dessous.
