# Phase A — Architecture et composants

## Choix à faire

1. Identifier les circuits indispensables à la fonction du projet. Pour chacun, relever les ressources utiles encore disponibles (ADC, amplificateurs opérationnels, comparateurs, minuteries, sorties de commande). Vérifier que les fonctions envisagées peuvent coexister dans le boîtier choisi.
2. Construire chaque bloc avec ces ressources et des composants discrets courants. Ne rechercher un circuit intégré auxiliaire qu’après avoir identifié une limite concrète. Choisir alors le circuit le plus simple qui convient.
3. Dimensionner d’abord avec des résistances à ±1 %. Comparer l’erreur à la précision demandée et aux limites électriques. Une cible interne plus exigeante que `SPEC.md` ne suffit pas à justifier une pièce de précision.
4. Vérifier faisabilité électrique et mécanique, interfaces, puissance, marges critiques, prix approximatifs et disponibilité AliExpress. Signaler une offre non confirmée.

## Exemple de mesure de courant

À partir du shunt, calculer la tension correspondant au plus petit pas utile. Étudier la lecture ADC directe avec filtre RC si le signal est exploitable, ou l’amplificateur interne du MCU avec des résistances externes si un gain est nécessaire. Vérifier la plage de tension des entrées, le sens du courant, l’erreur de zéro et la résolution. Retenir un circuit de mesure dédié seulement si ces solutions ne satisfont pas les exigences.

## Transmission au schéma de phase B

Avec `SPEC.md`, `BOM.csv` et `reports/A.md`, un agent sans historique doit pouvoir tracer les liaisons fonctionnelles et expliquer le rôle de chaque composant. Organiser le rapport par bloc. Utiliser un tableau de connexions, un schéma de principe ou des équations logiques quand ils sont plus lisibles que du texte.

- **Rôle.** Relier chaque bloc à l’exigence de `SPEC.md` qu’il satisfait. Identifier les composants par leur référence de BOM et leur fonction. Si une référence sert plusieurs fois, distinguer ses usages et leurs quantités. Regrouper les passifs identiques si leur affectation reste claire.
- **Câblage.** Indiquer les alimentations, masses, chemins de courant et signaux entre blocs. Pour chaque liaison, préciser la source, la destination et les composants intermédiaires. Reprendre les mêmes noms de signaux dans la BOM, le rapport et les éventuels tableaux de broches.
- **Commandes.** Préciser les niveaux actifs, les rappels, les états au démarrage et au reset, les conditions d’autorisation et la répartition entre matériel et firmware. Pour la logique, donner les conditions ou la table de vérité et affecter les voies utilisées. Vérifier que les ressources prévues suffisent.
- **Reprise.** Donner les valeurs critiques et leur justification, le schéma de référence et les écarts retenus. Signaler ce qui reste à dimensionner en B. Si une incertitude remet en cause la faisabilité ou le choix d’un circuit, la traiter en A avant validation.

Les passifs secondaires et quantités peuvent rester provisoires. Réserver à B la vérification détaillée des numéros de broches, symboles et empreintes, et à C les recherches STEP.

## Livrables

- `reports/A.md` avec les choix et les vérifications de faisabilité. Donner le nombre de circuits intégrés principaux et auxiliaires. Justifier en une ligne chaque auxiliaire et chaque exception de tolérance.
- `BOM.csv` au format commun de la racine.
