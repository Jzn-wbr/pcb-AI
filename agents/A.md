# Phase A — Architecture et composants

## Choix à faire

1. Identifier les circuits indispensables à la fonction du projet. Pour chacun, relever les ressources utiles encore disponibles (ADC, amplificateurs opérationnels, comparateurs, minuteries, sorties de commande). Vérifier que les fonctions envisagées peuvent coexister dans le boîtier choisi.
2. Construire chaque bloc avec ces ressources et des composants discrets courants. Ne rechercher un circuit intégré auxiliaire qu’après avoir identifié une limite concrète. Choisir alors le circuit le plus simple qui convient.
3. Dimensionner d’abord avec des résistances à ±1 %. Comparer l’erreur à la précision demandée et aux limites électriques. Une cible interne plus exigeante que `SPEC.md` ne suffit pas à justifier une pièce de précision.
4. Vérifier faisabilité électrique et mécanique, interfaces, puissance, marges critiques, prix approximatifs et disponibilité AliExpress. Signaler une offre non confirmée.

## Exemple de mesure de courant

À partir du shunt, calculer la tension correspondant au plus petit pas utile. Étudier la lecture ADC directe avec filtre RC si le signal est exploitable, ou l’amplificateur interne du MCU avec des résistances externes si un gain est nécessaire. Vérifier la plage de tension des entrées, le sens du courant, l’erreur de zéro et la résolution. Retenir un circuit de mesure dédié seulement si ces solutions ne satisfont pas les exigences.

## Niveau de détail

Les passifs secondaires et quantités peuvent rester provisoires. Reporter le détail des broches et empreintes en B, les recherches STEP en C.

## Livrables

- `reports/A.md` avec les choix et les vérifications de faisabilité. Donner le nombre de circuits intégrés principaux et auxiliaires. Justifier en une ligne chaque auxiliaire et chaque exception de tolérance.
- `BOM.csv` au format commun de la racine.
