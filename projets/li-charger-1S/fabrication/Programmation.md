# Li-CHARGER 1S · D2 · Interface firmware B11

**État au 22 décembre 2026.** Aucun source firmware, binaire ni procédure de compilation vérifiée. Fiche de développement pour U4 CH32V203C8T6 LQFP48. Avant flash, fournir révision compatible, versions des outils Debian, commandes reproductibles de construction, identification, écriture et vérification, puis enregistrer le résultat par carte.

## Accès et récupération

[Plan recto](Plan-C6-1.pdf), pogo au pas de 1,27 mm. Dans l’ordre des numéros, sens vu de la cible, JTP1 GND, 2 VLOG en mesure seule, 3 TX PA9 vers RX adaptateur, 4 RX PA10 depuis TX, 5 BOOT0, 6 NRST. USART1 logique 3,3 V, adaptateur haute impédance hors VLOG, aucune injection d’alimentation. TP21 SWDIO et TP22 SWCLK.

Après [premier allumage](Test-minimal.md), CHARGE OFF, USB présent, sans cellule. Maintenir le reset, BOOT0 à VLOG et contrôler PB2/BOOT1 bas avant libération de NRST. Identifier la ROM avec [wchisp série](https://github.com/ch32-rs/wchisp), arrêter si la cible diffère. Écrire puis vérifier l’image compatible seulement quand disponible. Relâcher BOOT0, réinitialiser et contrôler le démarrage Flash. Reprendre la séquence ROM en cas d’échec. Ne jamais forcer PB2 en sortie depuis le banc.

## Affectations et états

[48 broches de U4](MCU.csv). Les affectations indiquent les fonctions prévues. PA11/12 restent sans connexion sur le PCB. VLOG alimente la logique indépendamment de la sortie 3V3.

- Horloge interne, PD0PD1_RM dans AFIO_PCFR1. Vérifier la libération des fonctions de débogage partagées avant emploi de PA15, PB3 et PB4. Précharger les commandes à zéro avant activation. PC15 CHARGE_ON_N en entrée uniquement. PB13 en entrée avec rappel haut, I-REAL bas, I-SET haut. Garder TIM1_CH1N désactivé.
- PB5 POL_OK, PC14 CHG_N et PC13 PGOOD_N en entrée. PA8 ARM_REQ bas au reset. TIM1 sans remappage, CH1 actif haut forcé actif derrière MOE, PB12 BKIN sur PGOOD_N avec rappel externe. BKE = BKP = OSSI = 1, AOE = OIS1 = MOE = 0 initialement. Relire avant activation, aucun DMA sur MOE. Activer le watchdog. Une perte USB doit effacer MOE. Conserver BIF jusqu’à OFF sous USB valide, vérifier avant et après armement sur nouveau ON.
- PD0, PB4, PB2, PB3 portent ISET0 à 3 du poids faible au fort. CE haut pendant tout changement. Pour bits b0…b3, courant nominal en A ≈ 890 × (1/8660 + b0/9530 + b1/4750 + b2/2430 + b3/1210). Choisir le code le plus proche par pas de 100 mA. Code 0000 au démarrage et une fois par transition ON vers OFF ou perte USB. Aucune restauration automatique.
- PA0–3 et PA5 pour E1–5. Accepter un nouveau balayage seulement en OFF et I-SET après retrait du doigt. Ignorer les gestes en ON. Si présence incertaine en ON, désarmer et exiger OFF puis ON. Garder FULL éteint en cas de doute.
- CC1/CC2 sur PA6 ADC6 et PB0 ADC8, tension CC ≈ 1,43 × tension ADC. Calibrer chaque voie. Seuils sur CC de 0,66 et 1,23 V, lecture toutes les 5 ms, montée après 100 ms stables, réduction immédiate. PB8 USB_REQ exige PGOOD_N bas et une seule annonce 1,5 ou 3 A valide. PB9 USB_3A_SEL uniquement à 3 A. Par défaut ou ambiguïté, PB8, PB9 et PA8 bas. PD1 LOAD_EN bas jusqu’à stabilisation et source utilisable. Surveiller TS sur PA7 ADC7.

## Affichage

I²C1 PB6 SCL et PB7 SDA en drain ouvert, R38/R39 4,7 kΩ vers VLOG. U5 IS31FL3236A, AD broche 37 à GND, **adresse 7 bits 0x3C** (octet d’écriture 0x78). PA15 SDB bas coupe le pilote. Après activation, sortir de veille via registre 0x00, préparer PWM registre n et commande 0x25 + n pour OUTn, puis actualiser via 0x25. Voir [Lumissil, tables 1 à 5](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=7).

Suivre [LED.csv](LED.csv), les sorties sont permutées. Allumer les k premiers segments de chaque groupe D4–18 et D19–33. OUT31–34 pour les états, OUT35–36 coupées. I-REAL affiche la valeur absolue, pulsée en décharge. Ne pas déduire FULL du seul signal CHG_N.

## Calibration UART individuelle à implémenter

1. Mesurer VDDA contre VSSA et étalonner VREFINT. Corriger les conversions avec VDDA réelle. Moyenne de 1 000 lectures stabilisées par point. Si la référence est invalide, interdire charge et courant USB élevé.
2. Courant positif vers la cellule. PB15+/PB11− vers OPA1, PB1 ADC9, TP13. En volts, sortie ≈ 31 × VDDA / 63 − 0,60 × I en A. Zéro sous USB en OFF sans batterie, puis environ +1 A réellement mesuré sur émulateur isolé après autorisation du banc. Estimer le gain signé sur la tension corrigée du zéro dépendant de VDDA. Contrôler en décharge.
3. Tension différentielle J5.2 − J5.1. PB14+/PB10− vers OPA2, PA4 analogique ADC4, TP14. Réseau B11 R32/R34 120 kΩ et R33/R35 40,2 kΩ, rapport nominal 0,335. Sous USB en OFF, appliquer 3,2 et 4,2 V sur émulateur. Pour lecture x en volts, V = 3,2 + (x − x₁)/(x₂ − x₁) avec x₁ et x₂ aux deux points. Rejeter une pente incohérente.
4. Enregistrer en Flash par carte référence, VDDA, zéros et gains. Format et intégrité à définir avant implémentation. Relire après reset. Vérifier à des points distincts des points d’étalonnage, objectifs ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. Conserver les mesures brutes et corrigées.
