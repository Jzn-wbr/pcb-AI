# Spécifications — Li-CHARGER 1S

## 1. Nom et objectif
Concevoir un chargeur de laboratoire autonome pour batteries LiPo et Li-ion 1S à tension de fin de charge de 4,2 V. Utiliser le BQ24074 avec Power Path, un réglage manuel du courant et deux bargraphes à LED. Le PCB doit fonctionner sans microcontrôleur, sans firmware et sans ordinateur. Les cinq exemplaires du PCB ont le même assemblage complet. Prévoir deux sorties accessibles : Power Path (OUT) et 3,3 V régulés.

![Concept visuel du chargeur, masque vert](images/concept-pcb.png)

*Illustration conceptuelle, non à l'échelle et non issue de KiCad. Le nombre de LED, les graduations et les empreintes de l'illustration ne font pas foi : les exigences écrites ci-dessous priment. Les couleurs et les seuils exacts sont définis ci-dessous ; le rendu représente un concept esthétique et non un état de charge mesuré.*

## 2. Fonctions et critères de réussite

### Charge

- Charge CC/CV gérée par le BQ24074 pour une cellule compatible 4,2 V.
- Courant de charge réglable en continu par potentiomètre, consigne cible de 100 mA à 1,5 A (plage nominale, sous réserve des limites électriques, thermiques et de la cellule).
- Interrupteur CHARGE ON/OFF : commande de la charge sans couper l'affichage alimenté ni les sorties Power Path et 3,3 V lorsqu'une source valide est présente.
- L'utilisateur doit pouvoir consulter la consigne de courant et tension même lorsque la charge est arrêtée ou que la batterie est absente.
- La charge doit rester autonome, indépendamment de la partie affichage.

### Mesures et affichage

- Deux rangées horizontales de **15 LED chacune**, en mode bargraphe cumulatif.
- Tension réelle aux bornes de la batterie : plage 3,0–4,5 V, seuils de 3,1 à 4,5 V par pas de 0,1 V. Toutes les LED éteintes à 3,0 V ou moins ; les seuils supérieurs à 4,2 V signalent une tension anormale et ne constituent pas une consigne de charge.
- Courant : seuils 100, 200, …, 1500 mA. Aucune LED sous 100 mA. Afficher au choix le courant de consigne ou le courant de charge réellement mesuré côté batterie (pas le courant USB total).
- Un bouton poussoir MODE alterne I-SET / I-REAL avec anti-rebond et mémorisation matérielle ; deux voyants distincts et mutuellement exclusifs indiquent le mode actif.
- Quatre voyants d'état : PWR (entrée valide), CHG (charge en cours), FULL (fin de charge confirmée), FAULT (défaut détecté).
- **36 LED au total** : 30 de bargraphes + 2 de mode + 4 d'état.
- FULL ne doit pas s'allumer lorsque la batterie est absente, la charge désactivée ou interrompue par un défaut. CHG ne suffit pas à lui seul à distinguer tous ces états : définir et vérifier la logique analogique correspondante et les limites de détection.
- Couleurs imposées du bargraphe de tension (15 LED) :
  - 3,1 à 3,2V : rouge (tension basse, en dessous de 3,3 V).
  - 3,3 à 3,6 V inclus : orange (5 LED).
  - 3,7 à 4,2 V inclus : vert (6 LED).
  - 4,3 V : orange (1 LED).
  - 4,4 à 4,5 V inclus : rouge (2 LED ; surtension anormale).
  - Sous le premier seuil de 3,1 V, aucune LED du bargraphe n'est allumée. Les seuils sont des indications de tension, pas une estimation de capacité restante.
- Bargraphe de courant : bleu proposé ; voyants de mode et d'état différenciés. Sérigraphie lisible des seuils et unités.
- Précision, hystérésis et méthode de calibration : à proposer en phase A, avec une résolution utile de 100 mV / 100 mA.

### Sorties d'alimentation

- Sortie SYS OUT + GND : sortie Power Path du BQ24074, accessible sur un connecteur, non régulée à 3,3 V. Indiquer sur la sérigraphie sa tension variable ; documenter la plage réelle.
- Sortie 3V3 + GND : régulée à 3,3 V à partir de SYS OUT, fonctionnelle depuis l'USB ou la batterie dans sa plage d'utilisation normale.
- Choisir un régulateur approprié à toute la plage d'entrée LDO alors si tension en desssous de 3V3 la sortie 3v3 sera plus faible pas grave. Courant disponible et courant de pointe : TODO à définir en phase A ; ne pas promettre une puissance supérieure au budget disponible.
- Sortie VBUS 5V + GND provenant de l'USB.
- Les sorties et le chargeur doivent pouvoir fonctionner ensemble dans les limites de courant et de dissipation du système. Vérifier stabilité, comportement au branchement/débranchement de l'USB, et protection de la batterie en décharge.
- Pas de sortie de décharge de test ou de fonctions réseau pour cette révision.

## 3. Entrées/sorties, communications, connecteurs

- USB-C SMD, entrée 5 V uniquement ; pas de communication USB nécessaire.
- Connecteur batterie 1S détrompé ; référence, pas et polarité à valider selon les batteries réelles.
- Connecteur NTC externe pour une sonde placée au contact de la cellule.
- Trois connecteurs de sortie distincts et clairement identifiés : SYS OUT / GND (Power Path), 5V / GND (VBUS) et 3V3 / GND (régulée). Références et courant admissible à définir.
- Points de test identifiés : GND, VBUS, BAT+, OUT, ISET, ILIM, TS, CE, 3V3 et alimentation logique ; ajouter les points de mesure de courant, consigne et référence analogique nécessaires.
- Aucun Wi-Fi, Bluetooth, bus de communication externe ou connecteur de programmation imposé.

## 4. MCU / composants imposés ou interdits
- **Imposé : Texas Instruments BQ24074** (référence exacte du composant en stock à confirmer).
- **Interdit : microcontrôleur et firmware** pour le chargeur et l'affichage.
- Imposé : bargraphes réalisés avec des comparateurs analogiques et des seuils de référence précis, plus logique matérielle.
- Candidats à étudier : LM339B (ou comparateur quadruple approprié), INA180 ou amplificateur de courant analogique équivalent avec shunt, bascule type CD4013, multiplexeur analogique, référence de tension stable. Ces références ne sont pas imposées ; vérifier plages de mode commun, alimentation, tolérances et capacité des sorties.
- Privilégier les composants en stock et les composants courants, peu coûteux et actifs. Ne pas retenir le LM3914 obsolète sans accord.
- Le potentiomètre permet un réglage manuel indépendant du modèle de batterie. Concevoir le circuit pour ne pas dépasser la plage nominale du composant, y compris en cas de défaut de curseur. La consigne et le courant réel devront être mesurés indépendamment et correctement étalonnés.

## 5. Alimentation, tensions, courant de pointe, autonomie
- Entrée nominale USB-C 5 V. Détecter ou limiter correctement le courant autorisé par la source USB-C, en tenant compte du chargeur, de la logique, des LED et des charges sur SYS OUT et 3V3 ; aucun fonctionnement à 1,5 A garanti sur une source insuffisante.
- La plage 100 mA à 1,5 A est la consigne de charge nominale visée, non une obligation de fournir 1,5 A à toute tension de batterie et température.
- Dimensionner les résistances de programmation, la terminaison, le temporisateur, les alimentations analogiques, les protections, les pistes et les vias selon les datasheets et calculs.
- Limiter le courant des LED et vérifier le budget de courant dans le pire cas (toutes les LED actives).
- Alimentation de l'affichage de préférence par USB ; comportement sur batterie seule et consommation au repos à préciser en phase A, sans décharge parasite excessive.
- Prévoir la dissipation thermique du chargeur linéaire : pastille thermique correctement brasée, cuivre et vias thermiques selon datasheet, validation de la température et réduction du courant si nécessaire.

## 6. Batterie et protections

- Chimie : LiPo ou Li-ion, une seule cellule 1S compatible avec une charge à 4,2 V ; pas de LiHV, LiFePO4 ni de cellules en série/parallèle non prévues.
- Chargeur générique : aucune identification automatique de la batterie, aucun profil imposé par modèle/capacité et aucune liste de batteries à valider avant la conception. L'utilisateur choisit manuellement un courant adapté aux indications du fabricant de la cellule avant d'activer la charge.
- Protection contre l'inversion de polarité ; circuit de protection batterie 1S contre surtension, décharge excessive et surcourant/court-circuit, à vérifier y compris avec une cellule déjà protégée.
- NTC externe, seuils selon la cellule et le BQ24074 ; arrêter ou interdire la charge lorsque la température est hors plage, mais si la sonde est absente ne pas couper la charge simplementconsidérer quela température est ok.
- Maintenir les fonctions de terminaison et temporisation de sécurité. Ne pas utiliser l'affichage comme protection primaire.
- La plage nominale reste 100 mA à 1,5 A, avec limitation globale liée au BQ24074, à l'entrée USB et à la thermique, sans limitation programmable par profil de batterie. Le chargeur ne détermine pas automatiquement si le courant sélectionné convient à la cellule. Les protections électriques existantes et la surveillance NTC restent nécessaires.

## 7. Dimensions, forme, trous, hauteur, boîtier

- PCB rectangulaire et compact ; objectif de rester sous 100 × 100 mm.

- Quatre trous de fixation proposés ; diamètre, entraxes, hauteur et boîtier : TODO.
- Deux rangées de LED alignées, potentiomètre accessible, commandes et voyants regroupés, USB-C et batterie au bord.
- **Exigence ergonomique majeure : la sérigraphie doit structurer le PCB en zones fonctionnelles clairement délimitées, comme la façade d'un instrument de laboratoire.** Grouper visuellement chaque commande avec les indicateurs qu'elle contrôle. Utiliser des cadres blancs fins, des titres courts, une hiérarchie typographique cohérente, des alignements propres et des espaces suffisants. Ne pas disperser les contrôles ni les légendes sur le PCB.
- Zones à prévoir : USB IN ; BAT / NTC ; BATTERY VOLTAGE (15 LED et échelle) ; CHARGE CURRENT (15 LED, échelle, bouton MODE et voyants I-SET/I-REAL) ; CHARGE CONTROL (potentiomètre MIN/MAX et interrupteur ON/OFF) ; STATUS (PWR, CHG, FULL, FAULT) ; OUTPUTS (SYS OUT et 3V3) ; TEST POINTS.
- Laisser les graduations et unités visibles avec les composants montés. Indiquer nom du projet, révision, polarités et repères de montage. Aucun texte recouvert par une empreinte ou sur une ouverture de masque. Vérifier l'aspect d'ensemble via le rendu 3D du dessus avant validation du placement.

## 8. Fabrication et couches
- JLCPCB standard, FR4, masque de soudure **vert**, sérigraphie blanche, finition économique standard (HASL sans plomb si adaptée au QFN et au tarif).
- **Deux couches maximum si réalisable.** Concevoir et tenter le routage en 2 couches en priorité ; ne proposer 4 couches que si les contraintes électriques, thermiques ou de fabricabilité rendent le 2 couches inadapté, avec justification et accord explicite préalable. Épaisseur et stackup à valider.
- Profil DRC : import JLCPCB automatique selon stackup (voir AGENTS.md). Vérifier les capacités officielles du procédé et les règles de fabrication réellement appliquées ; ne pas utiliser de minima génériques inventés.
- Passifs 0805 de préférence, autres boîtiers si justifiés. Utiliser les bibliothèques vérifiées et composants réellement disponibles.

## 9. Quantité et budget PCB livré / composants

- 5 PCB identiques, tous destinés au même assemblage complet.
- Objectif précédemment défini : maximum 2-4 CHF pour le lot de PCB sans prix de livraison, à confirmer par un devis réel.
- Budget composants : TODO ; privilégier le stock existant et minimiser le coût total, sans sacrifier la sécurité.

## 10. Bonus

- Le dos du pcb n'ayant aucun composants dessus étant donné que le pcb sera monté à l'aide d'une plaque chauffante et de la pâte d'étain, je te laisse le choix d'un joli dessin en silk ou phrase inspirante. N'hésite pas à jouer avec le mask et la silk pour cela.
