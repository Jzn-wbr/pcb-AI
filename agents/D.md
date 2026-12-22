# Phase D — Routage programmatique

## Stratégie et ordre de routage

Router soi-même en privilégiant l’API native `pcbnew`. Si nécessaire, utiliser du code ponctuel propre au projet ou une édition structurée. Aucun autorouteur ni Freerouting. Recherche géométrique autorisée. Conserver le placement validé. Partir des boucles de courant de chaque mode, en régime continu et transitoire. Identifier références de tension, perturbateurs et chemins communs. Définir le rôle des couches et rendre les réservations de C vérifiables avant le premier tracé.

Adapter cet ordre à la physique du projet.

1. Créer et remplir les plans de référence. Protéger couloirs, zones thermiques et régions sensibles.
2. Relier pastilles et vias thermiques, puis les deux bornes des découplages.
3. Traiter boucles de commutation, ESD et autres chemins critiques.
4. Router la puissance avec les retours associés.
5. Protéger références analogiques, prises Kelvin et rétroactions.
6. Traiter RF, antennes, horloges, interfaces rapides et impédances contrôlées.
7. Router capteurs, entrées haute impédance et tactile.
8. Router bus numériques et signaux commutés.
9. Terminer commandes lentes et signaux secondaires.
10. Optimiser globalement et compléter les reprises de masse utiles.

Après chaque lot, remplir les zones, lancer le DRC et contrôler les chemins antérieurs sur le cuivre obtenu. Reprendre les lots couplés si nécessaire. Corriger ou justifier quantitativement toute dégradation significative avant de poursuivre.

## Références et retours

Sur deux couches, privilégier une face de référence continue et y limiter les traversées à de courts pontages locaux. Sur quatre couches, privilégier un plan adjacent aux signaux critiques. Examiner les faces ensemble, en particulier sous les processeurs, convertisseurs, oscillateurs, circuits analogiques et interfaces rapides.

Rechercher fentes, étranglements, impasses, îlots, détours et concentrations de courant dus aux pistes, trous, plages ou exclusions. Éviter de franchir une rupture de référence. Pour chaque transition d’un signal à fronts significatifs, suivre aussi le retour et prévoir une transition de référence adaptée à proximité. Justifier les reprises de masse par leur fonction. Suivre la topologie du fabricant sans séparer systématiquement AGND et DGND.

## Puissance et thermique

Dimensionner ensemble aller et retour, pistes, vias et isolements. Évaluer chute totale et pertes, en comptant sorties étroites, connecteurs, composants et vias. Élargir dès que possible et exploiter les surfaces continues. Limiter les changements de couche. Pour les vias en parallèle, considérer métallisation, partage du courant et redondance requise.

Pour chaque source de chaleur, suivre le chemin de la pastille aux surfaces utiles. Mesurer les étranglements et la position des vias. Comparer la continuité thermique et les pertes aux budgets et aux études de C.

## Analogique et signaux sensibles

Classer les réseaux selon impédance, amplitude, sensibilité et vitesse des fronts. Examiner sur toutes les couches les voisinages perturbateur–victime, longueurs parallèles, superpositions et croisements. Protéger le trajet tactile complet de la broche à l’électrode. Distinguer exposition géométrique et perturbation électrique. Comparer les erreurs plausibles au budget de mesure.

Préserver les références ADC, amplificateurs, capteurs et rétroactions des courants partagés. Conduire chaque prise Kelvin séparément jusqu’à sa pastille de mesure. Après remplissage, contrôler aussi les contacts avec les pistes, plages, vias et zones du même réseau.

## Géométrie et fabricabilité

Distinguer minima du fabricant, dimensions préférées et exceptions locales justifiées. Revenir aux dimensions préférées après les passages contraints. Privilégier les tracés directs à 45° ou orthogonaux. Supprimer microsegments inutiles, zigzags, dérivations mortes, détours et changements de largeur ou de couche évitables.

Vérifier angles rentrants, languettes, intervalles difficiles à graver, étranglements et espacements de même réseau hors couverture du DRC. Pour chaque jeu suspect, examiner le cuivre réuni sur la couche après remplissage, y compris pastilles, raccords, vias et zones. Mesurer le vide réellement à graver entre les bords. Écarter les distances entre segments qui traversent du cuivre continu. Vérifier séparément les encoches réelles et les prises Kelvin. Examiner les transitions vers les plages, la couverture des vias selon les règles communes et les déséquilibres thermiques à la refusion.

## Vias et zones avec pcbnew

En 9.0.2, vias traversants avec `via.SetWidth(pcbnew.F_Cu, pcbnew.FromMM(diametre_mm))`. Après rechargement vérifier diamètre, perçage, couronne, couches et net. Rejeter toute dimension nulle, négative ou incohérente. Sauvegarder et recharger avant remplissage, garder l’instance ZONE_FILLER vivante, sauvegarder puis vérifier remplissage et connexions.

## Mesures comparables

Conserver les mêmes conventions de mesure entre révisions et préciser celles des analyses externes utilisées. Pour les proximités, indiquer le seuil, les couches et la méthode de calcul des longueurs. Distinguer les distances entre axes des distances entre bords de cuivre. Si la convention change, recalculer les valeurs de référence avec la même méthode ou signaler les résultats non comparables.

Évaluer séparément les vias de signal, de puissance, de masse et thermiques. Pour les vias à plusieurs fonctions, préciser la fonction principale et les rôles secondaires sans les compter deux fois dans le total.

## Optimisation et validation

Après connexion complète, effectuer une passe globale obligatoire. Classer détours, vias, étranglements, coupures de retour et couplages critiques. Dérouter temporairement si utile, changer l’ordre, déplacer les pistes ou reprendre plusieurs réseaux ensemble. Comparer avant et après, y compris longueurs, changements de face et concentrations de vias. Arrêter lorsque les défauts importants sont corrigés et qu’aucun gain pertinent ne subsiste sans dégrader une priorité supérieure.

Après remplissage et relecture, comparer chaque contrainte critique de A à C avec le résultat, sa marge, les écarts, leurs conséquences, les corrections et les essais résiduels. Contrôler les paires différentielles et les impédances si présentes. Exiger ERC et DRC sans erreur, zéro connexion ouverte, parité schéma/PCB et avertissements justifiés. Compléter par une revue électrique, thermique, électromagnétique et de fabricabilité.

Ne pas soumettre à validation une violation critique sans dérogation explicitement acceptée. Si le placement empêche une solution satisfaisante, revenir en C avec une proposition précise et chiffrée.

## Livrables

Livrer le PCB routé, `reports/D.md` avec largeurs et vias, les résultats DRC et les rendus inspectés par couche cuivre, composites, masque, sérigraphie et 3D dessus, dessous et perspective. Préciser l’orientation du dessous.
