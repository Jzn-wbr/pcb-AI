# Phase C — Placement

## PCB et placement

Créer le PCB natif, son contour et son stackup. Respecter le schéma. Prioriser découplage, puissance, RF et connecteurs. Vérifier fixations, hauteurs, accès pogo, brasage, thermique et dégagement antenne toutes couches.

## Méthode de placement

Le placement prépare le fonctionnement électrique, la thermique, la mécanique et le routage. Sous réserve de SPEC.md, privilégier dans l’ordre suivant les critères de conception.

1. Sécurité et contraintes mécaniques impératives.
2. Fonctionnement électrique et intégrité des signaux.
3. Dissipation thermique et chemins de puissance.
4. Routabilité et continuité des retours de courant.
5. Fabricabilité, assemblage, test et maintenance.
6. Compacité, ergonomie et esthétique.

Conserver les alignements et regroupements visuels compatibles avec les performances électriques.

## Analyse préalable

- Lire les contraintes de B, y compris les champs d’implantation. Identifier les interfaces imposées, les composants dissipatifs et les boucles critiques.
- Classer les réseaux selon la sensibilité, le courant, la fréquence, la vitesse de commutation et les besoins de retour. Étudier les recommandations de placement des fabricants et les cartes d’évaluation pertinentes.
- Estimer les surfaces de cuivre, passages de pistes, vias et espaces libres nécessaires. Définir une organisation compatible avec l’empilage. En cas de conflit important, comparer quelques organisations générales avant de détailler le placement.

## Ordre de placement

1. Contour, fixations, connecteurs et interfaces imposées.
2. Zones interdites, isolation et dégagements mécaniques.
3. Puissance et composants dissipatifs.
4. Analogique sensible, références et capteurs.
5. Numérique, horloges et communications.
6. Découplages et composants associés à chaque circuit.
7. Composants secondaires, points de test et sérigraphie.

Adapter cet ordre aux dépendances. Placer ensemble les composants critiques d’un bloc avant de poursuivre.

## Optimisation globale du placement

Suivre chaque fonction de la source à la destination avec les branches et le retour de courant. À chaque remaniement important, mesurer les gains et régressions sur la puissance, les mesures, les références de masse, les commandes sensibles et les capteurs. Comparer les distances critiques et, selon le cas, les pertes, les chutes de tension et les possibilités de passage. Un meilleur chevelu global ne suffit jamais à justifier un détour critique. Comparer des organisations réellement différentes et motiver les compromis significatifs.

## Broches et canaux interchangeables

Rechercher les permutations possibles des GPIO, sorties LED, réseaux de résistances et circuits multicanaux. Étudier leur affectation physique pour réduire longueurs, croisements, vias et coupures des plans. Vérifier les caractéristiques électriques, les périphériques, les états au démarrage et les dépendances logicielles. En phase C, proposer à l’utilisateur une modification du schéma si elle réduit sensiblement les croisements ou facilite le routage tout en préservant le fonctionnement attendu. Présenter le gain avant et après, les éventuelles régressions et les adaptations logicielles nécessaires. Obtenir son accord avant modification, puis faire revalider les décisions concernées et le placement.

Par exemple, pour deux bargraphes, permuter les sorties équivalentes du pilote LED en fonction de la position des cathodes. Conserver les couleurs, l’ordre des graduations, les courants et le comportement au démarrage. Mettre à jour la table de commande du firmware et vérifier chaque correspondance entre sortie, LED et graduation dans le schéma et sur le PCB.

## Accessibilité des mesures

Pour chaque mesure, nommer les deux contacts et vérifier leur accès simultané après assemblage, contreparties présentes. Prévoir des masses locales pour les mesures précises et dynamiques. Éviter la prise sur les broches fines des circuits intégrés. Vérifier que les sondes et leurs raccordements préservent les départs Kelvin et les chemins de puissance.

## Continuité thermique

Pour chaque composant dissipatif, suivre le chemin du boîtier et de sa plage thermique éventuelle aux surfaces de cuivre de chaque couche à travers les vias. Mesurer largeur et longueur des étranglements et distance aux vias. Évaluer la surface effectivement reliée à la source et préserver sa continuité.

## Placement électrique

Partir des broches et des chemins de courant réels de chaque bloc. Orienter chaque composant pour raccourcir ses liaisons, limiter les croisements et dégager les départs. Rapprocher les composants associés des broches concernées. Minimiser la surface des boucles, préserver les retours et éviter les détours. Réserver les largeurs de cuivre et les changements de couche avant d’occuper les espaces libres. Éviter les regroupements par type qui éloignent les composants de leur fonction. Justifier les écarts importants au placement du fabricant.

Pour chaque passif, identifier le nœud dont la proximité apporte un bénéfice. Justifier les positions déterminantes des rappels, terminaisons, filtres, diviseurs, résistances de grille et rétroactions. Distinguer notamment la terminaison au connecteur du conditionnement du signal reçu par un ADC.

Placer les résistances de rappel, les filtres et les diviseurs selon l’impédance et la sensibilité du nœud. Raccourcir en priorité les portions à haute impédance. Placer les rappels de configuration de démarrage près des broches concernées.

## Découplage

Pour chaque paire alimentation et masse, repérer les broches, orienter les pastilles réelles du condensateur et minimiser la boucle complète de la broche alimentée au retour du circuit par les deux plages. Prévoir les vias, vérifier les obstacles, donner la priorité au condensateur haute fréquence selon le fabricant. Mesurer entre pastilles critiques et inspecter visuellement la boucle envisageable. Les centres des composants seuls ne suffisent pas.

## Puissance et thermique

- Reprendre courants continus, transitoires et pertes critiques de A et B. Réduire les boucles de puissance et de commutation. Écarter les composants sensibles des sources chaudes.
- Réserver les surfaces sur chaque couche et vérifier les dégagements réels des vias thermiques et de puissance. Contrôler les pads exposés et le procédé de brasage. Éviter les étranglements et protéger la dissipation des pistes, découpes et décorations incompatibles.
- Documenter les surfaces disponibles et leurs limites. Distinguer la faisabilité géométrique de la validation thermique.

## Analogique, mesure et intégrité des signaux

Regrouper capteurs, amplificateurs, références, filtres et composants selon leur chaîne fonctionnelle. Réduire les liaisons à haute impédance ou faible amplitude. Prévoir les départs Kelvin sur les pastilles, indépendants de la puissance. Conserver un cheminement cohérent des paires différentielles. Écarter horloges, PWM, convertisseurs, commandes de grille et autres perturbateurs. Placer les filtres près de la broche protégée selon le fabricant. Assurer un retour continu sans fractionnement arbitraire des masses. Vérifier toutes les couches, y compris sous les zones sensibles, et identifier les conflits avant validation.

## Points de test et programmation

Appliquer les règles communes des points de mesure. Privilégier le chemin naturel, surtout pour les mesures analogiques, références, réglages, horloges et communications rapides. Regrouper uniquement si le banc ou la mécanique le justifie. Prévoir les accès de masse adaptés. Contrôler le dégagement des sondes, pogo et connecteurs de programmation après montage. Identifier clairement signaux et polarités.

## Routabilité avant validation

- Examiner le chevelu global puis les réseaux critiques séparément. Réduire croisements et détours par rotation ou déplacement. Vérifier les sorties des boîtiers denses. Estimer les passages avec les largeurs, espacements et vias applicables.
- Réserver les passages de puissance et de mesure. Vérifier la continuité envisageable des plans de référence et les risques de fragmentation.
- Avant validation, réaliser sur une copie temporaire un essai de routage simultané des blocs critiques et des principales interconnexions entre blocs, avec les largeurs prévues et les plans remplis. Inclure les liaisons susceptibles de couper les retours et les références sous les circuits critiques. Identifier les détours et changements de couche excessifs qu’un déplacement de composant permettrait de supprimer.
- Comparer les variantes sur les boucles, pertes, surfaces thermiques, continuité des plans, couplages et changements de face. Le nombre de croisements du chevelu reste secondaire. Reprendre le placement si nécessaire. Transmettre à D les réservations mesurables avec couches, limites, fonction et critère de contrôle.

## Fabricabilité, assemblage et maintenance

Contrôler courtyards, corps réels, hauteurs, tolérances, accès de pose, brasage, inspection et reprise. Vérifier le procédé d’assemblage. Contrôler les connecteurs accouplés, câbles, débattements et sens d’insertion, ainsi que têtes de vis, rondelles, entretoises et accès des outils. Harmoniser les orientations polarisées lorsque compatible avec les contraintes électriques. Préserver les repères de polarité et de broche 1. Sérigraphier les références lorsque possible et fournir un plan d’assemblage complet.

## Ergonomie et esthétique

Regrouper commandes et indicateurs par fonction. Vérifier leur visibilité et leur accès en utilisation, les alignements, espacements et orientations. Contrôler les textes à taille réelle et après montage. Optimiser la surface en préservant les contraintes électriques, thermiques et d’assemblage.

## Profil DRC JLCPCB obligatoire

- Vérifier les [capacités officielles](https://jlcpcb.com/capabilities/pcb-capabilities) du procédé choisi, couches, cuivre, épaisseur, finition, perçages, masque et surcoûts. Préférer un profil officiel importable, sinon comparer [kicad-druid](https://github.com/Cimos/kicad-druid) aux capacités officielles. Ce profil communautaire est non officiel et incomplet.
- Pour 2 couches 1 oz utiliser `JLCPCB/JLCPCB-2L-1oz.kicad_dru`. Pour 4 couches 1 oz externe et 0,5 oz interne utiliser `JLCPCB/JLCPCB.kicad_dru`. Vérifier le stackup. Chercher une variante adaptée pour tout autre procédé.
- Archiver l’original dans `kicad/rules/` avec URL, version ou commit, date et SHA256. Copier dans `kicad/` sous le nom du PCB avec extension `.kicad_dru`. Aligner les contraintes globales du .kicad_pro. Ne jamais inventer ni affaiblir les limites.
- Vérifier la syntaxe et provoquer une violation sur copie de test pour prouver l’activation. En cas d’impossibilité, signaler le blocage et demander l’accord pour une alternative avant routage.

## Modèles STEP

Rechercher et vérifier les modèles STEP selon l’ordre commun. Embarquer les modèles retenus dans `kicad/libs/3d/` et les référencer via `${KIPRJMOD}/libs/3d/`. Importer dans un dossier temporaire. Étendre la recherche à Internet si nécessaire. Contrôler les dimensions, l’orientation et l’intégration de chaque modèle dans un export STEP.

## Livrables

Livrer le PCB placé avec le profil vérifié, les vues dessus, dessous et 3D et `reports/C.md`. Indiquer les connexions restantes et les modèles absents ou approximatifs.

Ajouter une vue avec références, le chevelu général, une vue des réseaux critiques, les réservations thermiques et un plan d’assemblage PDF complet. Regrouper ces vues dans un même PDF si utile. Inclure dans le rapport un tableau des contraintes critiques précisant critère, contrôle, résultat et marge quantifiable.

## Critères de fin de phase

Avant revue, contrôler la parité schéma-PCB, les exigences de B, le profil DRC et les violations géométriques. Inspecter les deux faces, la 3D et le chevelu. Vérifier boucles, découplages, retours, surfaces et vias thermiques, distances sensibles et dérivations de test, routabilité sur les couches prévues, fabrication, assemblage et ergonomie. Distinguer les contrôles dépendant du routage final des problèmes de placement encore corrigeables. Corriger ces derniers avant la revue. Un DRC géométrique vierge ne suffit pas pour valider C.
