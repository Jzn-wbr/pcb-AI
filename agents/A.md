# Phase A — Architecture et composants

**Viser une architecture simple, compréhensible et adaptée à l’usage réel.** Ne pas rechercher une solution théoriquement infaillible. Un cas hypothétique sans conséquence crédible sur la sécurité ou les exigences ne justifie ni un composant supplémentaire, ni une simulation, ni une recherche prolongée.

## Choisir l’architecture

1. **Lire les exigences.** Distinguer les limites impératives, les valeurs nominales ou approximatives et les préférences. Une graduation indicative ne fixe pas une tolérance de régulation. Respecter les limites électriques du fabricant.
2. **Partir du minimum fonctionnel.** Identifier les circuits principaux et reprendre leurs schémas d’application. Inventorier les ressources disponibles du MCU et des autres circuits (ADC, amplificateurs, comparateurs, minuteries, GPIO, fonctions de protection). Vérifier leur coexistence dans le boîtier retenu, y compris pendant la programmation.
3. **Regrouper les fonctions compatibles.** Réutiliser les ressources internes et les références courantes. Justifier chaque circuit intégré auxiliaire par une limite concrète. Accepter quelques passifs supplémentaires s’ils rendent le démarrage fiable, préservent une broche ou simplifient le câblage. Éviter de partager un composant si cela couple des fonctions qui doivent rester indépendantes.
4. **Savoir quand conclure.** Retenir le premier choix économique qui satisfait les exigences et les marges utiles. Vérifier le stock, le prix approximatif et la disponibilité AliExpress. Signaler les offres non confirmées. Poursuivre une comparaison seulement si elle peut changer la décision ou si `SPEC.md` l’exige.

Si les composants ou les variantes s’accumulent pour une seule fonction, interrompre cette recherche et réexaminer l’architecture. Si la complexité persiste, présenter à l’utilisateur l’exigence en cause, le coût en composants et la simplification possible avec ses conséquences. Obtenir son accord avant de modifier l’exigence.

## Résistances individuelles

Choisir des résistances individuelles, y compris pour les rappels et les séries de valeurs identiques. Exclure les réseaux de résistances en boîtier commun (resistor networks). Privilégier les 0603 du stock lorsque leurs caractéristiques conviennent. Regrouper les pièces identiques sur une ligne de BOM et compter chaque résistance à monter. Prévoir un repère et une empreinte par résistance pour permettre son placement au plus près des broches concernées.

## Vérifier ce qui peut changer le choix

- **Mesures analogiques.** Partir de la résolution utile. Examiner la lecture ADC directe ou par diviseur, puis l’amplification interne si nécessaire. Vérifier la référence de masse, le signe, la plage et l’erreur après calibration réaliste avant de retenir un circuit dédié. Commencer à ±1 % pour les résistances. Justifier toute précision supérieure par un calcul lié à l’exigence.
- **Alimentations.** Suivre le courant aller et retour pour chaque source et mode utile, au démarrage, hors tension et lors des transitions. Vérifier ce qui alimente les commandes avant leur activation, les états par défaut, les chutes de tension, la dissipation et les éventuels retours de courant.
- **Protections.** Pour chaque défaut demandé, préciser qui intervient, dans quelles conditions, avec quels composants et quelles limites. Si un risque concret impose une protection absente de `SPEC.md`, appliquer la règle d’accord préalable du fichier racine.
- **Effort proportionné.** Privilégier la fiche fabricant et un calcul de marge ciblé. Avant d’approfondir, identifier la décision que le résultat pourrait modifier. Arrêter dès que cette décision est étayée. Réserver les simulations aux exceptions définies à la racine.

## Revue avant validation

1. **Simplifier.** Repasser sur chaque bloc pour éliminer les doublons, les précisions inutiles et les circuits auxiliaires évitables. Préserver les composants qui rendent le fonctionnement robuste.
2. **Contrôler la couverture.** Confronter chaque exigence à la solution retenue. Résoudre en A ce qui conditionne la faisabilité électrique ou mécanique, la sécurité et le choix des composants. Réserver à B le détail du schéma et au prototype les mesures physiques. Pour chaque essai restant, préciser ce qu’il doit confirmer. Signaler tout écart bloquant.
3. **Relire sans la conversation.** Croiser les références, quantités, affectations, noms de signaux et décisions entre la BOM, le rapport, les éventuels tableaux de broches et les ADR. Retirer des instructions de câblage les solutions abandonnées. Intégrer ces conclusions au rapport existant sans créer de rapport supplémentaire.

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
