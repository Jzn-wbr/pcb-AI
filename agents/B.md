# Phase B — Schéma

## Schéma et composants

**Accord préalable sur la BOM.** Ne jamais modifier `BOM.csv` sans l’accord explicite de l’utilisateur. Avant toute modification, présenter les changements proposés (ajouts, retraits, substitutions, valeurs, quantités ou autres champs), leur motif et leurs conséquences. Attendre l’accord avant de les appliquer à la BOM et au schéma. Une demande de poursuivre la phase B ne vaut pas accord sur ces changements.

Créer le projet et le schéma principal éditables et portables dans `kicad/`, les feuilles secondaires dans `kicad/sheets/`. Vérifier les liens hiérarchiques depuis la racine du schéma. Finaliser les passifs et la BOM dans le respect de l’accord préalable.

## Objectif et déroulement

Le schéma est la référence pour comprendre, vérifier, implanter, router, programmer, assembler et dépanner la carte. Viser une lecture de l’architecture en une minute, puis permettre l’analyse de chaque fonction depuis sa feuille. Le PDF doit suffire au dépannage courant. Réserver les démonstrations, sources, arbitrages et résultats à l’unique `reports/B.md`.

Procéder en cinq étapes internes, architecture des feuilles, conception électrique par bloc, vérification électrique, mise en forme graphique et revue finale. Une seule validation humaine de fin de B, en conservant les accords requis sur la BOM, l’architecture et les protections.

### B1 — Préparation et architecture

Avant le dessin, inventorier fonctions, domaines d’alimentation, interfaces, flux de puissance, mesures et commandes. Définir les états attendus au démarrage, en reset, hors tension et en service. Organiser systématiquement plusieurs feuilles hiérarchiques avec titres fonctionnels. Regrouper les composants d’une même fonction. Identifier dès chaque bloc les contraintes à transmettre en C et D.

### B2 — Feuille principale

Montrer l’architecture complète. Favoriser sources à gauche, conversions et traitements au centre, charges et sorties à droite. Tracer les principaux flux d’énergie et de commande par des fils. Regrouper les signaux cohérents en bus si la lecture y gagne. Ne jamais aligner face à face des extrémités déconnectées pouvant suggérer une continuité. Indiquer dans chaque bloc numéro de feuille, fonction et composants principaux. Indiquer tensions, courants dimensionnants, domaines commutés, conditions d’activation, flux bidirectionnels et retours particuliers. Afficher le statut et les limites critiques ouvertes.

### B3 — Dessin des circuits

- **Compacité fonctionnelle.** Dessiner chaque circuit de manière compacte avant de dimensionner son cadre et de choisir le format de la feuille. Rapprocher les composants d’une même fonction et minimiser la longueur des fils, tout en respectant les dégagements, les alignements et la lisibilité. Réserver les espaces importants à la séparation des fonctions distinctes. Ne jamais étirer un circuit pour remplir une feuille ou un cadre. Adapter le contenant au circuit.
- Symboles normalisés, blocs titrés, entrées à gauche, sorties à droite, alimentations positives en haut et masses en bas lorsque possible. Aligner broches, composants, références et valeurs. Répéter la même disposition pour des circuits semblables.
- Grille de connexion par défaut de 1,27 mm. Fils horizontaux ou verticaux. Préférer les jonctions en T. Distinguer sans ambiguïté connexion et croisement. Éviter boucles graphiques, croisements inutiles et traversées de blocs étrangers.
- Câbler directement les fonctions locales. Réserver les labels aux interfaces, réseaux distribués et liaisons dont le dessin nuirait réellement à la lecture. Proscrire les collections de composants isolés reliés seulement par labels.
- Aucun fil ou cadre à travers un symbole, texte ou référence. Ménager des dégagements. Adapter le format à la densité, sans vide disproportionné.

### B4 — Lisibilité et typographie

Conventions du workspace en mm, sauf justification graphique.

| Titre principal | Titre de bloc | Annotation | Référence et valeur | Réseau | Numéro de broche |
|---|---|---|---|---|---|
| 3 à 5 | 2 à 2,5 | 1,5 à 1,8 | 1,27 à 1,5 | ≥1,27 | ≥1 |

Conserver au moins 0,635 mm libres autour des textes indépendants, hors éléments intrinsèques des symboles. Placer références et valeurs près du composant. Préférer les textes horizontaux et les unités électroniques conventionnelles. Contrôler couleur et niveaux de gris. Ne jamais coder une information essentielle uniquement par couleur.

### B5 — Symboles et composants

Consulter les fiches officielles et schémas d’application recommandés. Vérifier chaque référence fabricant, numéro de broche physique, fonction, type électrique, empreinte et pad exposé. Ne rien inventer. Signaler toute incertitude. Grouper les broches par fonction, montrer toutes alimentations, masses, références analogiques et pads exposés. Justifier les ouvertures fonctionnelles. Montrer polarités, G/D/S, diode intrinsèque et type des MOSFET. Pour les interrupteurs, identifier communs, positions et contacts simultanés, dessiner la liaison mécanique si utile.

Afficher ce qui conditionne l’emploi ou le remplacement. Garder le reste dans les propriétés KiCad et la BOM.

| Famille | Indications pertinentes |
|---|---|
| R, C, L | Valeur, tolérance ou puissance critique, tension, technologie et polarité des C, courant de saturation des L |
| Diodes et MOSFET | Référence, orientation, type, limites utiles de tension et courant |
| Shunts | Valeur, tolérance, puissance et prises Kelvin |
| Fusibles et PTC | Courant nominal, maintien et déclenchement avec conditions |
| Connecteurs et circuits intégrés | Fonction, brochage, polarité, tension, courant, référence complète et fonctions particulières |

### B6 — Réseaux et interfaces

Distinguer puissance, mesure, commande et rails permanents, commutés, régulés ou externes. Nommer explicitement les retours distincts. Éviter OUT, IN, CTRL ou SIGNAL seuls entre blocs. Employer le suffixe `_N` pour les logiques actives à zéro. Documenter niveaux, directions, rappels, reset, adresses et straps. Après renommage, vérifier la connectivité et synchroniser les documents, le brochage et le firmware concerné.

### B7 — Dimensionnement et annotations

Calculer tensions, courants, puissances, dissipation, tolérances, extrêmes et marges. Vérifier tension nominale et capacité effective sous polarisation et température ainsi que le découplage fabricant. Inscrire localement fonction, plages, courants nominaux et de pointe, gain, seuil, fréquence ou constante de temps, formule des valeurs critiques, état par défaut, activation, arrêt et limites. Distinguer garanties, valeurs typiques, calculs et objectifs. Ajouter les tables de vérité ou de modes nécessaires en présence de plusieurs commandes, interrupteurs ou sources. Vérifier séparément le câblage et les transitions.

### B8 — Vérification électrique systématique

Avant de finaliser chaque bloc, tenir dans `reports/B.md` une matrice des domaines, dépendances et signaux traversant des domaines indépendants. Pour chaque sens, examiner émetteur actif et récepteur éteint. Calculer tension aux broches, courant injecté, chemins via diodes internes, réalimentation, flottements, rappels, seuils et séquencement. Séparer fonctionnement recommandé et limites absolues. Vérifier flux normaux, inverses et transitoires, surtensions et diodes intrinsèques des MOSFET. Chiffrer les marges avec température et tolérances réelles. Qualifier chaque incertitude, son caractère bloquant et le contrôle restant.

| Situation | Contrôle minimal |
|---|---|
| Aucune source, puis chaque source seule | Résidus, réalimentation, autonomie |
| Sources simultanées, branchement et retrait dans chaque ordre | Partage, inversions de courant, transitoires |
| Démarrage, reset, programmation | États matériels avant logiciel, commandes et injection externe |
| Firmware absent ou bloqué | États sûrs indépendants du logiciel et limites des protections |
| Charge maximale, courts-circuits | Tension, courant, thermique, chemin et tenue de chaque élément |
| Inversions prévues par SPEC | Conduction, limites absolues et comportement de repli |

Aucune protection critique ne doit reposer uniquement sur le firmware. Respecter les règles communes sur les protections supplémentaires et les simulations.

### B9 — Préparation du placement et du routage

Localiser sur chaque feuille et regrouper dans une section de `reports/B.md` les contraintes par repère et réseau. Affecter chaque découplage à sa broche ou son groupe. Indiquer proximités, boucles critiques, chemins et courants dimensionnants, dissipation, pads thermiques, isolement, dégagements, contraintes mécaniques des connecteurs, commandes, indicateurs et capteurs. Identifier prises Kelvin physiques, retours de référence sans courant de puissance et réseaux sensibles. Matérialiser dans KiCad les contraintes nécessaires et donner en C/D une méthode de contrôle explicite pour tout ce que la connectivité seule ne garantit pas.

Pour chaque réseau sensible, préciser source, charge, impédance pertinente, perturbateurs et nœud à privilégier au placement. Repérer les points de réunion et les liaisons à garder indépendantes, même sur un même réseau. Si la topologie le justifie, représenter explicitement la réunion dans le schéma et le PCB. Conserver le retour physique recommandé par le fabricant.

Lors des permutations, examiner ensemble les sorties du boîtier, les retours, la proximité des périphériques et les conflits analogiques et numériques. Tester sur une implantation préliminaire quand le choix en dépend.

### B10 — Programmation, test et dépannage

Grouper programmation et débogage. Donner ordre physique, directions, tension de référence et conditions d’alimentation de la cible. Prévoir des points accessibles avec repère et signal. Vérifier la couverture des essais SPEC. Identifier les références particulières et les points interdits à la masse des instruments. Pour chaque mesure critique, documenter dans le rapport point, signal, référence, condition, valeur attendue, tolérance et limite établies.

### B11 — Revue graphique obligatoire

1. Exporter toutes les feuilles dans un seul PDF vectoriel, `reports/B.pdf`. Examiner chaque page du PDF en vue entière, puis les zones denses à taille de lecture. Générer uniquement `images/B.png` pour l’aperçu de la feuille principale. Ne pas générer d’images numérotées par feuille (`B-1.png`, `B-2.png`, etc.).
2. Contrôler intersections textes, fils, symboles et cadres, extrémités, jonctions, croisements, orientations et régularité des circuits répétés.
3. Lire références, valeurs, polarités et numéros. Confronter annotations et câblage.
4. Automatiser les contrôles géométriques possibles et conserver l’inspection visuelle. Corriger, réexporter et réinspecter. Documenter contrôles, limites et inspections impossibles qui restent ouvertes avant validation.
5. Vérifier chaque bloc en recherchant les espacements excessifs et les fils inutilement longs. Si sa largeur ou sa hauteur peut être sensiblement réduite sans dégrader la lisibilité ni les dégagements, le compacter. Réévaluer ensuite les dimensions des cadres et le format de la feuille.

### B12 — Revue finale indépendante

Reprendre les livrables sans s’appuyer sur les intentions du dessin. Relire successivement comme électronicien (exigences dans chaque état), concepteur PCB (implantation et routage sans hypothèse implicite), développeur embarqué (niveaux, démarrage, interfaces et commandes) et technicien (alimentation, mesures et diagnostic). Vérifier la cohérence de SPEC, ADR, BOM, schéma, empreintes, brochage MCU et rapport. Exécuter l’ERC, revoir types électriques, PWR_FLAG et broches libres. Après modification graphique, comparer exhaustivement les ensembles de broches de chaque réseau, y compris interfaces et broches libres. Ne présenter B à validation qu’après résolution des blocages et réalisation de tous les contrôles exigés.

## Vérifier la simplicité du schéma

- Avant d’ajouter un circuit intégré, vérifier les broches, les fonctions alternatives et les voies libres des circuits déjà retenus. Pour une mesure analogique, vérifier le trajet réel jusqu’à l’ADC, le gain, la plage d’entrée et la précision après calibration éventuelle.
- Finaliser les valeurs avec des résistances standard à ±1 %. Pour chaque tolérance plus serrée, vérifier que le calcul de phase A reste valable avec les valeurs réelles. Utiliser la tolérance courante dès qu’elle suffit. Une calibration ne remplace pas une limite matérielle exigée.
- Comparer les circuits intégrés auxiliaires du schéma à ceux validés en A. Justifier brièvement les écarts et les exceptions de tolérance dans `reports/B.md`. Si l’architecture validée change, appliquer la règle commune de nouvelle revue.

## Symboles et empreintes

Rechercher les symboles et empreintes selon l’ordre commun. Importer dans un dossier temporaire. Vérifier référence, broches, correspondance symbole/empreinte, dimensions, orientation, pas, pad thermique, masque, pâte, sérigraphie et courtyard. Ranger les symboles dans `kicad/libs/symbols/` et les bibliothèques `.pretty` dans `kicad/libs/footprints/`. Tester les nouvelles empreintes sur PCB temporaire avec le profil du fabricant.

## Contrôles

Contrôler alimentation, protections, tensions, GPIO, reset et boot. Selon le projet, vérifier ESP32 (strapping, pointes, antenne), USB-C (CC1/CC2, courant, ESD), LiPo (cellule, NTC, Power Path, protection indépendante, thermique, plage du régulateur). Exécuter ERC, justifier avertissements et PWR_FLAG.

## Livrables

Inspecter toutes les feuilles selon B11. Après une réorganisation graphique, comparer les connexions broche par broche avant et après, y compris les interfaces hiérarchiques. Livrer la racine et toutes les sous-feuilles éditables, le projet, `reports/B.md`, les résultats ERC, `reports/B.pdf` et `images/B.png`. Dans le rapport, renvoyer aux pages du PDF pour les sous-feuilles.

## Après validation de la phase B

Dès que l’utilisateur valide la phase B, copier les symboles et empreintes vérifiés du projet dans la bibliothèque commune [libraries/](../libraries/) à la racine du dépôt. Réutiliser les entrées identiques et vérifier toute différence avant de remplacer une entrée existante. Conserver les copies locales et les chemins relatifs du projet pour qu’il reste autonome.
