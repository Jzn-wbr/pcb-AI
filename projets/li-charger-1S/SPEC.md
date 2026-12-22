# Spécifications — Li-CHARGER 1S

## 1. Nom et objectif
Chargeur de laboratoire autonome pour batteries LiPo ou Li-ion 1S protégées uniquement, à fin de charge 4,2 V. Le BQ24074 assure la charge CC/CV et le Power Path. Un microcontrôleur économique et très répandu gère le curseur tactile, la consigne et les affichages. Utilisation sans ordinateur après programmation. Cinq PCB identiques dont deux ou trois à assembler avec trois sorties SYS OUT, VBUS et 3V3.

![Concept visuel du chargeur, masque vert](images/concept-pcb.png)

**Illustration libre, sans valeur de plan.** Ignorer les légendes (notamment I-CHARGE remplacé par I-REAL), les références, brochages, calibres et tensions imprimés sur l’image, le nombre et les couleurs des LED et leur allumage simultané. Le placement pourra évoluer. Seul le texte définit les exigences.

## 2. Fonctions et critères de réussite

### Charge

- Charge CC/CV gérée par le BQ24074 pour une cellule compatible 4,2 V.
Trois interrupteurs identiques MSS22D18 à glissière CMS (SMD), levier de 2 mm, deux positions stables et six contacts (DPDT). Vérifier la coupure avant fermeture sur le lot retenu. Repérer les fonctions dans le sens réel du déplacement.

| Commande | Fonction |
|---|---|
| I-SET / I-REAL | Afficher la consigne ou le courant réel de la batterie à tout moment, y compris en pleine charge. La sélection ne modifie ni la consigne ni la charge et ne déverrouille jamais le curseur en ON. |
| NTC ON / OFF | Activer la surveillance ou sélectionner explicitement son contournement. Marquer OFF « BYPASS ». |
| CHARGE ON / OFF | Autorisation générale de charge. OFF impose matériellement l’arrêt via CE même si le logiciel est bloqué. L’affichage et les sorties restent utilisables selon les sources présentes. |

- Régler la consigne par balayage du doigt sur un curseur capacitif linéaire intégré au PCB, sans potentiomètre ni sélecteur de gamme. Électrodes de cuivre segmentées et imbriquées sous masque isolant continu. Définir la géométrie, les dégagements, les masses, le blindage et la protection ESD selon les recommandations du fabricant du contrôleur retenu.
- Réglage tactile aussi continu que possible de 100 mA à 1 500 mA nominaux, croissant de gauche à droite. En I-SET, le bargraphe indique la consigne approximative avec une résolution de 100 mA. Aucune précision fine de sélection exigée. Définir le pas électronique en phase A en privilégiant la simplicité, la robustesse et le coût.
- Sous USB valide, permettre le réglage et la consultation de la consigne avant de brancher la cellule et charge coupée. Afficher la tension réelle dès qu’une cellule est présente, même charge coupée. La tension cible de 4,2 V est fixe et imprimée.
- Autoriser le réglage uniquement en CHARGE OFF et I-SET. En ON, ignorer tout geste, même pendant une pause ou après la fin de charge. Ne mémoriser aucun geste pour plus tard. Au retour en OFF, attendre le retrait du doigt puis un nouveau balayage. Tester contact isolé, doigt posé au démarrage, humidité, parasites USB et commutation des LED.
- Vérifier sur prototype la sensibilité, la répétabilité et l’absence de modification intempestive de la consigne dans tous les modes d’alimentation et d’affichage.
- Initialiser la consigne à 100 mA au démarrage, à chaque passage de CHARGE ON vers OFF et dès la perte USB, même sur batterie et en I-REAL. Appliquer la remise à 100 mA une seule fois par transition. En OFF stable, permettre un nouveau réglage en I-SET, y compris sans cellule sous USB. Ne jamais restaurer la valeur précédente au retour USB.
- **Changement de batterie** — Mettre CHARGE sur OFF avant de débrancher. Brancher la nouvelle cellule en OFF, vérifier sa polarité et sa compatibilité, régler ou confirmer le courant en I-SET puis passer sur ON. Si la carte était déjà en OFF, vérifier quand même la consigne avant chaque nouvelle cellule. Sérigraphier « CHARGE OFF BEFORE BATTERY CHANGE » près de BAT.
- La détection électronique de présence est indicative. Aucun délai de détection de remplacement n’est garanti. En ON, une absence détectée inhibe la charge et impose un retour OFF puis ON. Un échange non détecté en ON peut conserver la consigne précédente. Respecter la répartition des protections matérielles du §6. Après perte USB, exiger OFF observé sous USB valide puis ON. Tester le retour USB avec CHARGE resté sur ON.

### Mesures et affichage

- Deux rangées horizontales de **15 LED chacune**, en mode bargraphe cumulatif.
- Tension réelle aux bornes de la batterie : plage 3,0–4,5 V, seuils de 3,1 à 4,5 V par pas de 0,1 V. Toutes les LED éteintes à 3,0 V ou moins ; les seuils supérieurs à 4,2 V signalent une tension anormale et ne constituent pas une consigne de charge.
- Courant, couleur bleue proposée. En I-SET, afficher la consigne de charge. En I-REAL, mesurer le courant net signé au connecteur batterie, indépendamment de la consigne. Afficher sa valeur absolue, en charge comme en décharge, y compris lorsque la batterie complète une entrée USB insuffisante. Sur batterie seule, inclure les sorties, la logique, les LED et les pertes de conversion. La consigne de charge ne limite pas le courant de décharge.
- Seuils de 100 à 1 500 mA par pas de 100 mA. Sous 100 mA, barre éteinte même si la carte consomme. Au-delà de 1 500 mA, barre saturée. Dimensionner la mesure en A pour le courant maximal dans les deux sens. Si la cellule est détectée absente ou la présence incertaine, éteindre les barres de tension et de courant réel, conserver I-SET disponible.
- **34 LED** au total, soit 30 pour les deux bargraphes et quatre pour les états. Sérigraphier les graduations et unités.

#### États souhaités

| Situation | PWR vert | CHG orange | FULL vert | FAULT rouge |
|---|---|---|---|---|
| Aucune source utilisable | — | — | — | — |
| Batterie seule, USB absent ou invalide | Clignotement lent | — | — | — |
| Batterie seule, défaut détecté, carte encore alimentée | Clignotement lent | — | — | ✓ |
| USB valide, batterie en appoint | ✓ | — | — | — |
| Batterie absente | ✓ | — | — | — |
| Charge désactivée ou en attente d’autorisation | ✓ | — | — | — |
| Charge effective, précharge ou phase CV comprise | ✓ | ✓ | — | — |
| Fin de charge confirmée | ✓ | — | ✓ | — |
| Défaut NTC en mode ON | ✓ | — | — | ✓ |
| Temporisation dépassée | ✓ | — | — | ✓ |
| Polarité inversée détectée | ✓ | — | — | ✓ |

✓ signifie allumé fixe, — éteint. PWR clignote lentement sur batterie seule et reste fixe sous USB valide. En I-REAL, faire pulser la barre en décharge et la maintenir fixe en charge. Un défaut détecté est prioritaire quelle que soit la source. Effacer CHG et FULL dès la perte de l’entrée USB. Effacer FULL au retrait détecté, en cas de doute sur la présence, à la désactivation, à la reprise de charge ou sur défaut. CHG peut rester allumé sous 100 mA. Ne jamais conclure à FULL sur la seule base de CHG, de la tension ou d’un courant faible. En A, établir comment distinguer chaque état, y compris les impulsions de détection batterie et les pauses thermiques. Signaler toute ambiguïté et garder FULL éteint en cas de doute.

#### Échelles
- Couleurs imposées du bargraphe de tension (15 LED) :
  - 3,1 à 3,2V : rouge (tension basse, en dessous de 3,3 V).
  - 3,3 à 3,6 V inclus : orange (4 LED).
  - 3,7 à 4,2 V inclus : vert (6 LED).
  - 4,3 V : orange (1 LED).
  - 4,4 à 4,5 V inclus : rouge (2 LED ; surtension anormale).
  - Sous le premier seuil de 3,1 V, aucune LED du bargraphe n'est allumée. Les seuils sont des indications de tension, pas une estimation de capacité restante.
- Précision, hystérésis et méthode de calibration : à proposer en phase A, avec une résolution utile de 100 mV / 100 mA.

### Sorties d'alimentation

- Sortie SYS OUT + GND : sortie Power Path du BQ24074, accessible sur un connecteur, non régulée à 3,3 V. Indiquer sur la sérigraphie sa tension variable ; documenter la plage réelle.
- Sortie 3V3 + GND : régulée à 3,3 V à partir de SYS OUT, fonctionnelle depuis l'USB ou la batterie dans sa plage d'utilisation normale.
- Utiliser un LDO pour la logique et la sortie 3V3. Sans USB, en dessous de la marge de régulation, une baisse de 3V3 est admissible. Sans superviseur externe, exploiter le détecteur de tension et le reset internes du MCU. La tension logique peut descendre sous 3 V avant la coupure du pack. Documenter tension minimale, courant continu et pointes admissibles selon la source et la dissipation.
- Sortie VBUS 5V + GND alimentée uniquement par l’USB. Sur batterie seule, maintenir SYS OUT et 3V3 dans leurs plages spécifiées, même en CHARGE OFF. Ne pas réinjecter de courant vers VBUS. Aucun convertisseur élévateur 5 V prévu.
- Les sorties et le chargeur doivent pouvoir fonctionner ensemble dans les limites de courant et de dissipation du système. Vérifier stabilité, comportement au branchement/débranchement de l'USB, et protection de la batterie en décharge.
- Pas de sortie de décharge de test ou de fonctions réseau pour cette révision.

## 3. Entrées/sorties, communications, connecteurs

- USB-C SMD, entrée 5 V uniquement, sans communication USB.
- Protéger les deux lignes CC1 et CC2 du port USB-C contre les décharges électrostatiques (ESD) au plus près de l’embase. Préserver la détection du courant annoncé sur CC1 et CC2.
- Batterie 1S protégée branchée directement sur une embase JST-PH détrompée à deux contacts au pas de 2,00 mm sur le PCB, sans pièce mécanique supplémentaire pour détecter le retrait. Convention de câblage selon la [photo fournie](images/PH-reference.png), vue de droite avec les contacts métalliques visibles et les fils vers la gauche, rouge (+) en haut et noir (−) en bas. Vérifier la polarité réelle avant branchement.
- Connecteur NTC externe pour une sonde placée au contact de la cellule.
- Trois connecteurs de sortie distincts et clairement identifiés : SYS OUT / GND (Power Path), 5V / GND (VBUS) et 3V3 / GND (régulée). Références et courant admissible à définir.
- Sérigraphier près de chaque connecteur le courant maximal autorisé lorsque cette sortie est utilisée seule.
- Points de test identifiés : GND, VBUS, BAT+, OUT, ISET, ILIM, TS, CE, 3V3 et alimentation logique ; ajouter les points de mesure de courant, consigne et référence analogique nécessaires.
- Pads de programmation par pogo-pins, accessibles sur carte assemblée, repérés et documentés. Choisir le pas et le brochage avec le MCU. Prévoir masse, référence de tension et accès de récupération. Éviter toute alimentation en retour par le programmateur. Aucun réseau requis.

## 4. Composants et firmware

- MCU simple et très répandu, hors famille ESP32, programmable par UART depuis les pads pogo dès la première programmation.
- BQ24074 imposé, référence exacte du lot commandé à vérifier. Tous les autres choix reviennent à la phase A. Comparer coût complet, disponibilité, documentation, programmation sous Debian, ressources tactiles et analogiques, nombre de broches et pilotage des LED. Acquisition tactile intégrée ou externe. Aucun comparateur ni pilote particulier imposé.
- Prévoir sources du firmware, procédure reproductible de compilation, programmation, vérification et calibration. Tester chaque exemplaire assemblé. L’extinction de l’affichage ne doit pas perturber la régulation CC/CV matérielle.
- Définir en A la commande de la résistance équivalente ISET et sa loi de conversion. Vérifier limites, tolérances, transitoires et défauts. Borner matériellement le courant maximal. Garantir un état sûr pendant démarrage, programmation, chute de tension, perte de commande ou blocage logiciel. Vérifier la coupure sur défaut et l’absence de reprise incontrôlée.

## 5. Alimentation, tensions, courant de pointe, autonomie
- Entrée nominale USB-C 5 V. Détecter ou limiter correctement le courant autorisé par la source USB-C, en tenant compte du chargeur, de la logique, des LED et des charges sur SYS OUT, VBUS et 3V3. En cas de défaut sur une sortie, un dépassement du courant annoncé est admissible pendant quelques instants, dans les conditions du §6. Limiter et protéger la sortie VBUS qui contourne le chargeur. Aucun fonctionnement à 1,5 A garanti sur une source insuffisante.
- La graduation maximale I-SET correspond à une consigne approximative de 1 500 mA. Le BQ24074 limite matériellement le courant dans ses limites électriques. Le courant réel dépend des tolérances, de la source USB, des charges et de la température. Conserver les 15 graduations jusqu’à 1,5 A pour I-REAL.
- Dimensionner les résistances de programmation, la terminaison, le temporisateur, les alimentations analogiques, les protections, les pistes et les vias selon les datasheets et calculs.
- Limiter le courant des LED et vérifier le budget de courant dans le pire cas (toutes les LED actives).
- Sur batterie seule, tant que la tension logique reste dans sa plage de fonctionnement, maintenir en continu le MCU, la mesure de tension, la sélection I-SET / I-REAL, les bargraphes et les voyants d’état, sans bouton de réveil ni extinction temporisée. Respecter la coupure de décharge profonde intégrée à la batterie, sans chemin parasite qui la contourne. En A, chiffrer la consommation propre et l’autonomie selon la luminosité et la charge externe. Vérifier les transitions USB dans les deux sens avec les sorties chargées.

### Dissipation thermique

À 5 V et 3,0 V cellule, 1,5 A donnerait environ 3 W dans le trajet linéaire sans charge externe. C’est un point de dimensionnement théorique. Vérifier les régimes réellement accessibles, la tension USB maximale, les pertes Power Path et LDO, l’ambiante et la ventilation.

- Braser le pad exposé à la masse, répartir la chaleur sur de larges surfaces de cuivre GND des deux faces avec plusieurs vias traversants. Vérifier drainage de pâte, fabrication standard et compatibilité avec la plaque chauffante. Préserver le cuivre thermique des motifs décoratifs et éloigner le curseur de la zone chaude.
- Pas de radiateur imposé. Si nécessaire, étudier un dissipateur couplé au cuivre du verso après refusion avec isolation électrique et dégagement mécanique, ou une réduction du courant soutenu. Soumettre tout changement de montage ou de couches avant adoption.
- En A, estimer le courant soutenable selon les conditions. Sur prototype, mesurer courant réel et températures stabilisées du boîtier, du PCB et des zones accessibles pour plusieurs tensions batterie et charges externes. Documenter le déclassement avant de promettre un courant continu. Voir [TI BQ24074, implantation et thermique](https://www.ti.com/lit/ds/symlink/bq24074.pdf).

## 6. Batterie et protections

**Uniquement une batterie 1S LiPo ou Li-ion 4,2 V avec circuit de protection intégré.** Brancher ses deux fils de sortie protégés directement sur BAT. Marquer « PROTECTED 1S ONLY » près du PH, en plus des polarités et de la consigne de changement en OFF.

### Répartition des protections

| Fonction | Responsable | Couverture exigée |
|---|---|---|
| Charge normale | PCB, BQ24074 | Régulation CC/CV à 4,2 V, consigne maximale d’environ 1,5 A avec limitation matérielle par le BQ24074, terminaison, temporisation de sécurité et régulation thermique du chargeur. |
| Coupures de secours de la cellule | Batterie | Surtension, décharge profonde, surcourant en charge et en décharge, court-circuit aux bornes protégées. Aucun second protecteur de cellule sur le PCB. |
| Polarité inversée au PH | PCB | Bloquer le courant dangereux dans les deux ordres de branchement, avec ou sans USB. Le détrompeur et la protection interne de la batterie ne suffisent pas. |
| Court-circuit sur SYS OUT, VBUS ou 3V3 | PCB | Limiter ou couper chaque sortie indépendamment de la protection de la batterie, y compris sous USB seul. Utiliser MOSFET et fusible réarmable PTC sur chaque sortie. Une surintensité est admissible pendant quelques instants, le temps que les protections réagissent. Vérifier son amplitude, sa durée et la tenue des composants, y compris en cas de court-circuit prolongé. |
| Arrêt et réarmement | PCB | OFF impose CE inactif même si le MCU se bloque. Conserver les conditions de réarmement et de remise à 100 mA du §2. |
| Température de la cellule | PCB et sonde externe | Utiliser l’entrée TS du BQ24074. En NTC ON, interdire la charge si la sonde est absente, ouverte, en court-circuit ou hors plage. En BYPASS, aucune surveillance de température de la cellule par le PCB. |

Fixer la sonde au contact de la cellule. Choisir le mode NTC en CHARGE OFF. Aucun basculement automatique vers BYPASS. Un contact défaillant ou une commutation ne doit pas simuler une température valide en ON. Documenter la sonde, ses seuils et les cellules compatibles. Les autres protections restent actives dans les deux modes.

### Limites d’utilisation

- Exclure les cellules nues, y compris les 18650 non protégées, les batteries dont la protection est inconnue ou défectueuse, les LiHV, LiFePO4 et assemblages de plusieurs cellules. Un connecteur PH ne prouve pas la présence d’une protection.
- La carte ne détecte ni la présence ni le bon fonctionnement du protecteur interne. Elle ne garantit aucune coupure de secours si celui-ci manque ou tombe en panne. Ne jamais raccorder directement les bornes brutes de la cellule ni contourner une coupure.
- L’utilisateur vérifie l’état, la polarité, la protection, les limites de courant et de température du fabricant. Il choisit la consigne avant ON. Aucun profil ni identification automatique. Même 100 mA peut être excessif. En cas de doute, ne pas brancher.
- Le remplacement en ON est interdit. La détection de présence est indicative et ne garantit ni l’identification d’un échange rapide ni la remise à zéro dans ce cas. L’affichage ne constitue pas une protection.

### Essais sur émulateur limité en courant avant toute cellule réelle

- Vérifier l’inversion en OFF dans les deux ordres de branchement et l’inhibition si ON est demandé avec une polarité incorrecte. Tester séparément le retrait accidentel en ON.
- Vérifier le retour à 100 mA sur ON → OFF après forte consigne et l’absence de remise à zéro au seul changement d’affichage.
- Tester chaque sortie en court-circuit pour chaque source applicable. Vérifier la coupure de la batterie en décharge et l’absence de contournement par les mesures.
- Reproduire une protection interne déclenchée, une tension inconnue et une décharge profonde. Ne pas forcer la réactivation du protecteur. Tester les défauts de sonde et de sélecteur.

## 7. Dimensions, forme, trous, hauteur, boîtier

- PCB rectangulaire et compact ; objectif de rester sous 100 × 100 mm.

- Quatre trous de fixation proposés ; diamètre, entraxes, hauteur et boîtier : TODO.
- Deux rangées de LED alignées, commandes et voyants regroupés, USB-C et batterie au bord.
- En phase C, traiter le placement du curseur en priorité avec la puissance et la thermique. Privilégier un bord du PCB avec accès dégagé au doigt.
- Réserver la zone des électrodes sur toutes les couches, sans composants, pistes étrangères ni décoration conductrice.
- Garder les pistes tactiles courtes et limiter les couplages parasites. Éloigner des électrodes et de leurs pistes les signaux commutés, les lignes des LED multiplexées et les pistes de puissance.
- **Exigence ergonomique majeure : la sérigraphie doit structurer le PCB en zones fonctionnelles clairement délimitées, comme la façade d'un instrument de laboratoire.** Grouper visuellement chaque commande avec les indicateurs qu'elle contrôle. Utiliser des cadres blancs fins, des titres courts, une hiérarchie typographique cohérente, des alignements propres et des espaces suffisants. Ne pas disperser les contrôles ni les légendes sur le PCB.
- Zones à prévoir : USB IN ; BAT / NTC ; BATTERY VOLTAGE (15 LED et échelle) ; BATTERY CURRENT (15 LED, échelle, interrupteur I-SET / I-REAL et curseur) ; CHARGE CONTROL (CHARGE ON/OFF et NTC ON/OFF) ; STATUS (PWR, CHG, FULL, FAULT) ; OUTPUTS (SYS OUT, VBUS et 3V3) ; PROGRAMMING ; TEST POINTS.
- Laisser les graduations et unités visibles avec les composants montés. Indiquer nom du projet, révision, polarités et repères de montage. Aucun texte recouvert par une empreinte ou sur une ouverture de masque. Vérifier l'aspect d'ensemble via le rendu 3D du dessus avant validation du placement.

## 8. Fabrication et couches
- JLCPCB standard, FR4, masque de soudure **vert**, sérigraphie blanche, finition économique standard (HASL sans plomb si adaptée au QFN et au tarif).
- **Deux couches maximum si réalisable.** Concevoir et tenter le routage en 2 couches en priorité ; ne proposer 4 couches que si les contraintes électriques, thermiques ou de fabricabilité rendent le 2 couches inadapté, avec justification et accord explicite préalable. Épaisseur et stackup à valider.
- Profil DRC : import JLCPCB automatique selon stackup (voir AGENTS.md). Vérifier les capacités officielles du procédé et les règles de fabrication réellement appliquées ; ne pas utiliser de minima génériques inventés.
- Passifs 0603 de préférence, autres boîtiers si justifiés. Utiliser les bibliothèques vérifiées et composants réellement disponibles.

## 9. Quantité et budget PCB livré / composants

- 5 PCB identiques, dont 2 ou 3 à assembler entièrement. Conserver le nombre de composants de E8 (`1097c54`), soit 142 pièces par carte et une sonde externe en sus. Dimensionner le stock pour trois montages.
- Objectif précédemment défini : maximum 2-4 CHF pour le lot de PCB sans prix de livraison, à confirmer par un devis réel.
- Aucun plafond de prix pour les composants. Privilégier le stock existant et les références courantes à bas prix, en minimisant le coût total sans sacrifier la sécurité.

## 10. Montage et décoration

Tous les composants sur le dessus pour la refusion sur plaque chauffante. Au verso, prévoir un dessin ou une phrase en sérigraphie, avec jeu de masque possible si compatible avec l’isolation, la dissipation et le fonctionnement tactile.
