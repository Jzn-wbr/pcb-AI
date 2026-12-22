# Li-CHARGER 1S · D3 · Interface firmware B12

**État au 22 décembre 2026.** Aucun source firmware, binaire ni procédure de compilation vérifiée. Fiche de développement pour U4 CH32V203C8T6 LQFP48. Avant flash, fournir révision compatible, versions des outils Debian, commandes reproductibles de construction, identification, écriture et vérification, puis enregistrer le résultat par carte.

## Accès et récupération

[Plan recto](../reports/E.pdf#page=6), pogo au pas de 1,27 mm. Dans l’ordre des numéros, sens vu de la cible, JTP1 GND, 2 VLOG en mesure seule, 3 TX PA9 vers RX adaptateur, 4 RX PA10 depuis TX, 5 BOOT0, 6 NRST. USART1 logique 3,3 V, adaptateur haute impédance hors VLOG, aucune injection d’alimentation. TP21 SWDIO et TP22 SWCLK.

Après [premier allumage](../reports/E.pdf#page=10), CHARGE OFF, USB présent, sans cellule. Maintenir le reset, BOOT0 à VLOG et contrôler PB2/BOOT1 bas (R56 de 5,1 kΩ) avant libération de NRST. Identifier la ROM avec [wchisp série](https://github.com/ch32-rs/wchisp), arrêter si la cible diffère. Écrire puis vérifier l’image compatible seulement quand disponible. Relâcher BOOT0, réinitialiser et contrôler le démarrage Flash. Reprendre la séquence ROM en cas d’échec. Ne jamais forcer PB2 en sortie depuis le banc.

## Affectations et états

[48 broches de U4](#brochage). Les affectations indiquent les fonctions prévues. PA11/12 restent sans connexion sur le PCB. VLOG alimente la logique indépendamment de la sortie 3V3.

- Horloge interne, PD0PD1_RM dans AFIO_PCFR1. Vérifier la libération des fonctions de débogage partagées avant emploi de PA15, PB3 et PB4. Précharger les commandes à zéro avant activation. PC15 CHARGE_ON_N en entrée uniquement. PB13 en entrée avec rappel haut, I-REAL bas, I-SET haut. Garder TIM1_CH1N désactivé.
- PB5 POL_OK, PC14 CHG_N et PC13 PGOOD_N en entrée. PA8 ARM_REQ bas au reset. TIM1 sans remappage, CH1 actif haut forcé actif derrière MOE, PB12 BKIN sur PGOOD_N avec rappel externe. BKE = BKP = OSSI = 1, AOE = OIS1 = MOE = 0 initialement. Relire avant activation, aucun DMA sur MOE. Activer le watchdog. Une perte USB doit effacer MOE. Conserver BIF jusqu’à OFF sous USB valide, vérifier avant et après armement sur nouveau ON.
- PD0, PB4, PB2, PB3 portent ISET0 à 3 du poids faible au fort. CE haut pendant tout changement. Pour bits b0…b3, courant nominal en A ≈ 890 × (1/8660 + b0/10000 + b1/4700 + b2/2430 + b3/1210). Pour les consignes 100 à 1 500 mA par pas de 100, utiliser les codes décimaux 0 à 5 puis 7 à 15, sans le code 6. Courants nominaux calculés en mA dans cet ordre : 103, 192, 292, 381, 469, 558, 747, 838, 927, 1028, 1117, 1205, 1294, 1394, 1483. Code 0000 au démarrage et une fois par transition ON vers OFF ou perte USB. Aucune restauration automatique.
- PA0–3 et PA5 pour E1–5. Accepter un nouveau balayage seulement en OFF et I-SET après retrait du doigt. Ignorer les gestes en ON. Si présence incertaine en ON, désarmer et exiger OFF puis ON. Garder FULL éteint en cas de doute.
- CC1/CC2 sur PA6 ADC6 et PB0 ADC8, tension CC ≈ 1,43 × tension ADC. Calibrer chaque voie. Seuils sur CC de 0,66 et 1,23 V, lecture toutes les 5 ms, montée après 100 ms stables, réduction immédiate. PB8 USB_REQ exige PGOOD_N bas et une seule annonce 1,5 ou 3 A valide. PB9 USB_3A_SEL uniquement à 3 A. Par défaut ou ambiguïté, PB8, PB9 et PA8 bas. PD1 LOAD_EN bas jusqu’à stabilisation et source utilisable. Avant et pendant la charge, reconstruire TS = V(ADC7 sur PA7) × 84/33 avec R26 de 51 kΩ et R27 de 33 kΩ. Exiger 0,48 à 1,20 V et vérifier après calibration une erreur ramenée à TS de 35 mV maximum. Lecture invalide ou non calibrée, maintenir ARM_REQ et USB_REQ bas.

## Affichage

I²C1 PB6 SCL et PB7 SDA en drain ouvert, R38/R39 4,7 kΩ vers VLOG. U5 IS31FL3236A, AD broche 37 à GND, **adresse 7 bits 0x3C** (octet d’écriture 0x78). PA15 SDB bas coupe le pilote. Après activation, sortir de veille via registre 0x00, préparer PWM registre n et commande 0x25 + n pour OUTn, puis actualiser via 0x25. Voir [Lumissil, tables 1 à 5](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=7).

Suivre la [table des LED](#led), les sorties sont permutées. Allumer les k premiers segments de chaque groupe D4–18 et D19–33. OUT31–34 pour les états, OUT35–36 coupées. I-REAL affiche la valeur absolue, pulsée en décharge. Ne pas déduire FULL du seul signal CHG_N.

## Calibration UART individuelle à implémenter

1. Mesurer VDDA contre VSSA et étalonner VREFINT. Corriger les conversions avec VDDA réelle. Moyenne de 1 000 lectures stabilisées par point. Si la référence est invalide, interdire charge et courant USB élevé.
2. Courant positif vers la cellule. PB15+/PB11− vers OPA1, PB1 ADC9, TP13. En volts, sortie ≈ 0,48573 × VDDA − 0,52941 × I en A. Zéro sous USB en OFF sans batterie, puis, après validation initiale selon la procédure ci-dessous et autorisation du banc, environ +1 A réellement mesuré sur émulateur isolé. Estimer le gain signé sur la tension corrigée du zéro dépendant de VDDA. Contrôler en décharge.
3. Tension différentielle J5.2 − J5.1. PB14+/PB10− vers OPA2, PA4 analogique ADC4, TP14. Réseau B12 R32/R34 120 kΩ et R33/R35 33 kΩ, rapport nominal 0,275 (TP14 à 1,155 V pour 4,2 V). Sous USB en OFF, appliquer 3,2 et 4,2 V sur émulateur. Pour lecture x en volts, V = 3,2 + (x − x₁)/(x₂ − x₁) avec x₁ et x₂ aux deux points. Rejeter une pente incohérente.
4. Enregistrer en Flash par carte référence, VDDA, zéros et gains. Format et intégrité à définir avant implémentation. Relire après reset. Vérifier à des points distincts des points d’étalonnage, objectifs ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. Conserver les mesures brutes et corrigées.

### Calibration absente, corrompue ou incompatible

Exigence à implémenter. Invalider les coefficients de B11. Au démarrage avant tout armement, après écriture et à chaque défaut détecté, contrôler la présence du bloc complet, sa version, l’identité de carte, l’intégrité des données et la cohérence physique des coefficients. Rejeter notamment une référence non valide, des nombres non finis, une pente tension non positive, un gain courant de signe incorrect ou un écart de contrôle hors objectifs. Le format Flash, le contrôle d’intégrité et les bornes de plausibilité restent à spécifier et tester avant diffusion.

- Au moindre échec, inhiber immédiatement la charge (MOE = 0, PA8 bas), puis ramener PB8 et PB9 bas et ISET à 0000 une fois CE haut. Maintenir l’inhibition même après retour USB. Aucune substitution automatique par des gains nominaux. Signaler FAULT si le pilote est disponible, éteindre CHG, FULL et les barres de mesure invalides. Exposer le motif sur UART.
- Garder le diagnostic et la lecture brute accessibles. En atelier, établir les premiers coefficients sans autoriser la charge avec un bloc invalide. Pour le gain initial, utiliser un courant de décharge mesuré indépendamment sur émulateur isolé, USB retiré, en tenant compte du signe. Si le courant est insuffisant pour un étalonnage fiable, suspendre la procédure. Réserver le point en charge à la vérification ou à l’affinage après validation du premier jeu sur banc. Ne jamais lever le verrou sur simple commande UART.
- Réécrire le bloc complet, redémarrer, relire et contrôler sur des points indépendants. Reprendre seulement après succès, OFF observé sous USB qualifié puis nouvel ON et conditions normales de charge satisfaites. Tester bloc vierge, écriture interrompue, bit altéré, mauvaise carte et valeurs incohérentes avec intégrité correcte. Vérifier le repli puis la récupération, y compris si SW1 reste sur ON.

### Réarmement USB

À la perte de PGOOD_N actif bas, désarmer, effacer CHG et FULL et remettre la consigne à 100 mA une seule fois, y compris en I-REAL. Un retour USB avec SW1 resté ON ne doit jamais suffire. Une position OFF observée uniquement hors USB ne compte pas. Après reset avec SW1 sur ON, imposer la même séquence OFF sous USB valide puis ON. Voir [fiche individuelle, étape 8](../reports/E.pdf#page=10) et [conditions du banc](../reports/E.md#mise-en-service).

## Brochage

| broche | nom | affectation | sens |
|---|---|---|---|
| 1 | VBAT | VLOG | alim |
| 2 | PC13 | PGOOD_N | in |
| 3 | PC14 | CHG_N | in |
| 4 | PC15 | CHARGE_ON_N | in |
| 5 | PD0 | ISET0 | out |
| 6 | PD1 | LOAD_EN | out |
| 7 | NRST | RESET_N | pogo |
| 8 | VSSA | GND | alim |
| 9 | VDDA | VLOG | alim |
| 10 | PA0 | TKEY0 | tactile |
| 11 | PA1 | TKEY1 | tactile |
| 12 | PA2 | TKEY2 | tactile |
| 13 | PA3 | TKEY3 | tactile |
| 14 | PA4 | OPA2_OUT1_ADC4 | analogique |
| 15 | PA5 | TKEY5 | tactile |
| 16 | PA6 | CC1_ADC6 | adc |
| 17 | PA7 | TS_ADC7 | adc |
| 18 | PB0 | CC2_ADC8 | adc |
| 19 | PB1 | OPA1_OUT1_ADC9 | analogique |
| 20 | PB2 | ISET2 | out |
| 21 | PB10 | OPA2_CH0N | analogique |
| 22 | PB11 | OPA1_CH0N | analogique |
| 23 | VSS_1 | GND | alim |
| 24 | VDD_IO_1 | VLOG | alim |
| 25 | PB12 | PGOOD_N | in |
| 26 | PB13 | AFFICHAGE_MODE | in |
| 27 | PB14 | OPA2_CH0P | analogique |
| 28 | PB15 | OPA1_CH0P | analogique |
| 29 | PA8 | ARM_REQ | out |
| 30 | PA9 | UART_TX | pogo |
| 31 | PA10 | UART_RX | pogo |
| 32 | PA11 | USB_DM_ROM | reserve |
| 33 | PA12 | USB_DP_ROM | reserve |
| 34 | PA13 | SWDIO | debug |
| 35 | VSS_2 | GND | alim |
| 36 | VDD_2 | VLOG | alim |
| 37 | PA14 | SWCLK | debug |
| 38 | PA15 | LED_SDB | out |
| 39 | PB3 | ISET3 | out |
| 40 | PB4 | ISET1 | out |
| 41 | PB5 | POL_OK | in |
| 42 | PB6 | I2C_SCL | bidir |
| 43 | PB7 | I2C_SDA | bidir |
| 44 | BOOT0 | BOOT0_SEL_0603_10k_GND | pogo |
| 45 | PB8 | USB_REQ | out |
| 46 | PB9 | USB_3A_SEL | out |
| 47 | VSS_3 | GND | alim |
| 48 | VDD_IO_3 | VLOG | alim |

## LED

| LED | indication | couleur | sortie_U5 | broche_U5 | registre_PWM | registre_commande |
|---|---|---|---|---|---|---|
| D4 | 3,1 V | Rouge | OUT21 | 20 | 0x15 | 0x3A |
| D5 | 3,2 V | Rouge | OUT19 | 18 | 0x13 | 0x38 |
| D6 | 3,3 V | Orange | OUT18 | 16 | 0x12 | 0x37 |
| D7 | 3,4 V | Orange | OUT16 | 14 | 0x10 | 0x35 |
| D8 | 3,5 V | Orange | OUT14 | 12 | 0x0E | 0x33 |
| D9 | 3,6 V | Orange | OUT13 | 11 | 0x0D | 0x32 |
| D10 | 3,7 V | Vert | OUT11 | 9 | 0x0B | 0x30 |
| D11 | 3,8 V | Vert | OUT10 | 8 | 0x0A | 0x2F |
| D12 | 3,9 V | Vert | OUT8 | 6 | 0x08 | 0x2D |
| D13 | 4,0 V | Vert | OUT7 | 5 | 0x07 | 0x2C |
| D14 | 4,1 V | Vert | OUT5 | 3 | 0x05 | 0x2A |
| D15 | 4,2 V | Vert | OUT4 | 2 | 0x04 | 0x29 |
| D16 | 4,3 V | Orange | OUT2 | 44 | 0x02 | 0x27 |
| D17 | 4,4 V | Rouge | OUT1 | 43 | 0x01 | 0x26 |
| D18 | 4,5 V | Rouge | OUT26 | 25 | 0x1A | 0x3F |
| D19 | 100 mA | Bleu | OUT24 | 23 | 0x18 | 0x3D |
| D20 | 200 mA | Bleu | OUT23 | 22 | 0x17 | 0x3C |
| D21 | 300 mA | Bleu | OUT22 | 21 | 0x16 | 0x3B |
| D22 | 400 mA | Bleu | OUT20 | 19 | 0x14 | 0x39 |
| D23 | 500 mA | Bleu | OUT17 | 15 | 0x11 | 0x36 |
| D24 | 600 mA | Bleu | OUT15 | 13 | 0x0F | 0x34 |
| D25 | 700 mA | Bleu | OUT12 | 10 | 0x0C | 0x31 |
| D26 | 800 mA | Bleu | OUT9 | 7 | 0x09 | 0x2E |
| D27 | 900 mA | Bleu | OUT6 | 4 | 0x06 | 0x2B |
| D28 | 1000 mA | Bleu | OUT3 | 1 | 0x03 | 0x28 |
| D29 | 1100 mA | Bleu | OUT25 | 24 | 0x19 | 0x3E |
| D30 | 1200 mA | Bleu | OUT27 | 26 | 0x1B | 0x40 |
| D31 | 1300 mA | Bleu | OUT28 | 27 | 0x1C | 0x41 |
| D32 | 1400 mA | Bleu | OUT29 | 28 | 0x1D | 0x42 |
| D33 | 1500 mA | Bleu | OUT30 | 29 | 0x1E | 0x43 |
| D34 | PWR | Vert | OUT31 | 30 | 0x1F | 0x44 |
| D35 | CHG | Orange | OUT32 | 31 | 0x20 | 0x45 |
| D36 | FULL | Vert | OUT33 | 32 | 0x21 | 0x46 |
| D37 | FAULT | Rouge | OUT34 | 33 | 0x22 | 0x47 |
