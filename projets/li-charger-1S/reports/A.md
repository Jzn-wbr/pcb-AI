# Li-CHARGER 1S — Architecture proposée

**Phase A à valider · 18 décembre 2026.** Proposition simplifiée de 136 pièces au lieu de 138, avec les 34 LED et les trois sorties. Protection inverse proposée, à qualifier. Aucun essai matériel.

[Spécification](../SPEC.md) · [BOM provisoire](../BOM.csv) · [Broches du MCU](MCU.csv) · [Décisions](../ADR.md)

## Simplifications proposées avant modification de la BOM

Base `d5adb7b` décrite ci-dessous. Sur 136 pièces, 34 sont des LED, 37 des résistances ou réseaux et 27 des condensateurs. Les quatre changements suivants donneraient **environ 125 pièces**, à passifs secondaires comparables. Économie indicative de **1,74 à 6,85 CHF par carte** aux prix de la BOM, si les nouvelles résistances coûtent autant que les anciennes.

| Exigence | Proposition | Gain prévu et contrepartie |
|---|---|---|
| Blocage logiciel (§4) | Utiliser l’IWDG du CH32 sur son oscillateur indépendant, déjà prévu pour le repli USB. Garder CE matériel en OFF et inactif au reset. | 3 pièces, TPS3431, CWD et un découplage présumé. Perte de la surveillance externe. Vérifier reset, broches et réarmement sur blocage. |
| Entrée 5 V (§5) | Alimenter directement le BQ et le TPS2553 de VBUS depuis le port, selon [TI fig. 9-2 et 10-12](../sources/bq24074.pdf). Conserver Rd, ESD, EN2 et les trois limiteurs de sortie. | 3 pièces, TPS259530, 1 kΩ ILM et 22 nF. Plus d’écrêtage ni de limitation globale par eFuse. Vérifier capacité totale avant les interrupteurs (<10 µF), appel et retours. Source 5 V conforme uniquement. |
| Mesure et CTN (§2 et §6) | Alimenter le pont CTN et ses deux seuils par VLOG. Mesurer VLOG sur l’entrée VBUS de l’[INA226 fig. 8-1](https://www.ti.com/lit/ds/symlink/ina226.pdf), indépendante du shunt, pour convertir les codes ADC. Conserver la mesure différentielle PH et la fenêtre matérielle. | 3 pièces, REF3320 et deux condensateurs. Vérifier l’erreur lors des variations de VLOG, l’autoéchauffement CTN et la calibration. Le registre de puissance ne représente plus celle du pack. |
| Réglage approximatif (§2) | Garder 8,87 kΩ et quatre branches 9,53 / 4,75 / 2,40 / 1,20 kΩ à 0,1 %, deux voies TMUX puis deux NMOS. Même loi et même ILIM. | 2 pièces, une résistance et un NMOS. 16 codes au lieu de 32, 100 à 1 493 mA nominaux, pas de 90 à 94 mA. Les 15 graduations restent accessibles par arrondi. R minimale calculée 595,28 Ω. |

**À conserver.** Le reset interne du CH32 peut descendre à 1,9 V, sous les 2,7 V du pilote et de l’INA226. Garder le TPS3808. Conserver le registre et la logique tant que la coupure de CE, le gel en ON et la perte USB sur batterie ne sont pas assurés autrement. Garder le TLV7011 pour l’amorçage, le TLV3704 pour la fenêtre CTN, le TMUX pour CC et ISET. Le TLV9004 reste à dimensionner pour mesurer PH− flottant. Les résistances de cette mesure ne sont pas encore détaillées. Aucun gain compté sur ces blocs.

## Choix principaux de la base à 136 pièces

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](../sources/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec six [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c) et programmation UART. Prix de départ relevés chez LCSC de [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour le STM32F072RBT6. Vérifier le curseur et le démarrage UART sur prototype. |
| Mesure | [INA226](https://www.ti.com/lit/ds/symlink/ina226.pdf) fig. 8-1 et shunt Kelvin 10 mΩ, plage ±8,19 A. Mesure différentielle aux bornes PH pour exclure les pertes du retour. Cibles après calibration ±20 mV et ±20 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. Deux canaux libres. Remplace deux registres, trois PMOS, leurs rappels et les 34 résistances LED. SDB rappelé bas au démarrage. |
| Mécanique | Essayer 95 × 85 mm, deux couches, quatre M3, refusion dessus. Réserver 60 × 12 mm au curseur sur les deux faces, loin de la puissance. Pogo au pas de 1,27 mm dans l’ordre GND, VREF en mesure, TX, RX, BOOT0, NRST. |

## Charge et alimentation

**Consigne.** Le 74HC273 mémorise le code et le bit d’armement. Retour asynchrone à zéro sur défaut, perte USB ou passage sur OFF. Charger le registre en OFF après validation du code, avec impulsion dédiée sur PD0 (horloge interne). Interdire l’écriture en ON. Garder contact CE indépendant, superviseur et watchdog. Valider l’ordre des signaux et les niveaux hors tension en B.

ISET permanent de 8,87 kΩ. Un [TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf) commande 19,6 et 9,76 kΩ. Trois AO3400A commutent 4,87 / 2,49 / 1,24 kΩ. Avec 890 / R en ampères et 2 Ω typiques par voie du TMUX, 32 codes donnent environ 100 à 1 495 mA. Avec ±0,1 %, R équivalente reste entre 594,7 et 8 879 Ω, dans les 590–8 900 Ω TI. Le calcul haut avant ILIM atteint 1 640 mA. Conserver ILIM et contrôler les transitoires contre la limite de 1,5 A.

**USB-C 5 V par ADC.** [ST AN5225, fig. 3 et tableaux 6–7](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf#page=9). Une Rd de 5,1 kΩ ±1 % par CC vers GND, ESD conservée. Relier séparément CC1 à PA6 et CC2 à PB0 via deux voies du TMUX1511 (fig. 8-1, protection hors tension jusqu’à 3,6 V). Ouvrir ces voies jusqu’à stabilisation de VLOG. Garder PB1 pour la référence. La fenêtre CTN matérielle alimente SAFE_OK et l’INA226 mesure I-REAL. Les mesures ADC de CTN et ISET disparaissent, les points de test restent. Déduire la présence de la tension différentielle et du courant.

**Démarrage sans batterie.** [eFuse fig. 58](https://www.ti.com/lit/ds/symlink/tps2595.pdf) activée par l’entrée 5 V, rampe 22 nF. Elle alimente le BQ, puis OUT alimente le LDO et le MCU. EN1 fixé à GND, EN2 rappelé bas par 10 kΩ ([TI, tableau 7-2](../sources/bq24074.pdf)). CE rappelé haut depuis OUT avec commande à drain ouvert compatible OUT, LED et sorties externes bloquées au démarrage. LED éteintes, 24 mA de logique et pilote plus 0,08 mA de repos du LDO demandent environ 25 mA sur OUT, sous les 90 mA minimum disponibles. Vérifier les pointes en B.

| Annonce sur une seule CC, PGOOD actif | Commande du BQ | Courant USB estimé en régime établi |
|---|---|---|
| Démarrage, défaut ou mesure incertaine | EN2 bas, charge et VBUS externe coupées | BQ limité à 90–100 mA, auxiliaires en plus |
| 1,5 A | EN2 haut, ILIM 1,50 kΩ | ≤ 1 159 + 155 + 2 = 1 316 mA |
| 3 A | EN2 haut, ajouter 5,62 kΩ en parallèle | ≤ 1 468 + 155 + 2 = 1 625 mA |

Calcul avec 1 720 A·Ω, résistances à −1 %, 155 mA réservés pour VBUS et 2 mA pour les circuits hors BQ. SYS et 3V3 partagent ILIM. Sans annonce suffisante, limiter la logique et garder les sorties coupées sans batterie. Sur batterie seule ou en appoint avec annonce insuffisante, réactiver SYS, 3V3 et l’affichage après démarrage.

**Commande.** PD1 en GPIO après remappage, USB_REQ rappelé bas. Qualifier EN2 et EN du TPS2553 VBUS par USB_REQ, PGOOD et reset libéré. PC15 en drain ouvert, USB_3A_N rappelé haut puis inversé pour la branche 3 A. N’activer cette branche qu’après validation de 3 A. Exiger en plus l’armement et les sécurités pour CE. Toute perte USB efface l’armement et impose une nouvelle qualification.

Lire les deux CC toutes les 5 ms. Plages attendues 0,70–1,16 V et 1,31–2,04 V. Seuils 0,66 et 1,23 V, budget d’erreur cible ±30 mV. Accepter une hausse après 100 ms stables dans la plage attendue, revenir immédiatement au niveau sûr si doute, perte ou baisse. Viser un repli sous [60 ms, tSinkAdj](https://core-electronics.com.au/attachments/localcontent/USBType-CSpecR2_109804815f5.pdf#page=237). Prévoir le watchdog interne indépendant, délai maximal visé 30 ms, alimenté après acquisition valide ou repli effectué. Le TPS3431 à 200 ms typiques ne suffit pas seul. En B vérifier délais cumulés, réinsertion rapide, état des GPIO en ROM, erreurs ADC, appel initial et retours. La détection dépend du firmware. Alimentation 5 V uniquement, l’écrêtage à 5,7 V typique ne garantit pas les 5,5 V de fonctionnement du TPS2553.

**Sorties continues visées, sans surintensité autorisée.** SYS variable, environ 4,4 V sous USB et tension pack moins pertes sur batterie, 350 mA ([TPS22950C fig. 10-1](https://www.ti.com/lit/ds/symlink/tps22950.pdf), 2,21 kΩ, seuil 380–620 mA). VBUS USB seul et 3V3 chacun 100 mA ([TPS2553 fig. 9-6](https://www.ti.com/lit/ds/symlink/tps2553.pdf), 210 kΩ, seuil 110–150 mA à valeur exacte). En B vérifier le maintien logique en court-circuit.

**LDO commun.** [AP2112K-3.3TRG1, schéma type p. 2 et caractéristiques p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf), 20 en stock à identifier. Relier VIN et EN à OUT interne avant la protection SYS, 1 µF céramique effectif de chaque côté. VLOG alimente la carte et le TPS2553 de sortie. À 300 mA, chute typique 125 mV, maximum 200 mV à 25 °C. Viser OUT ≥3,5 V pour réguler, hors chute du TPS2553. En dessous, la tension et la luminosité des LED bleues peuvent baisser. À 4,5 V et 159 mA, le LDO dissipe environ 0,19 W, soit +35 °C avec 184 K/W indicatifs. Contrôler l’échauffement près du BQ.

**Autonomie indicative.** À 3,7 V, 34 LED à 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA, LDO 0,08 mA et décharge BAT 3,7 mA donnent 62 mA. Sur 600 mAh utilisables, environ 9,7 h ou 16,5 h à 25 % de luminosité. Avec SYS et 3V3 au maximum et toutes les LED, environ 512 mA et 1,2 h. La capacité utilisable dépend du seuil d’arrêt et de la charge.

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 60 mA, courant soutenable estimé à 354 mA sous 5 V et 271 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- **Retour commuté.** [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html) adapté au Power Path. PH+ rejoint BAT par 10 mΩ. [AO3400A](../sources/AO3400A.pdf) source GND, drain PH− isolé, chute à 1,5 A de 72 mV à 48 mΩ et 25 °C. Deux [SS14](../sources/ss12.pdf) anodes GND, cathodes respectives PH− pour l’amorçage et PH+ pour limiter les excursions négatives.
- **Démarrage sans USB.** Garder les sorties et LED coupées. POL_OK commande le retour hors USB sans attendre le MCU ni la libération du reset. À 3,4 V pack, budgets de 0,50 V Schottky, 0,01 V shunt et 0,10 V BQ donnant 2,79 V en entrée du LDO (minimum 2,5 V). Avec 0,20 V de chute, VLOG estimé à 2,59 V pour amorcer le comparateur et la logique de grille. Après fermeture du NMOS, avec 0,05 V au lieu de 0,50 V, VLOG estimé à 3,04 V. Cible à vérifier à froid, la chute BQ sous 3 V sur BAT reste à mesurer. Démarrage à 3,0 V non garanti. Utiliser l’USB si nécessaire.
- **Batterie faible.** [TPS3808G30 fig. 8-1](https://www.ti.com/lit/ds/symlink/tps3808.pdf) sur VLOG, seuil descendant 2,79 V ±1,5 % (2,748 à 2,832 V), au-dessus des 2,7 V du pilote LED et de l’INA226. Au reset, désactiver charge, sorties et LED. Contrôler au banc les creux et redémarrages sous charge, la précision ADC et la commutation de grille. Un arrêt anticipé reste possible. Le superviseur ne déconnecte pas la batterie.
- **Polarité.** [TLV7011](../sources/tlv7011.pdf) sur VLOG, IN+ à PH+/2 par deux 100 kΩ. IN− reliée à PH−, PH+, GND et VLOG par 100 kΩ, 30 kΩ, 31,6 kΩ et 1 MΩ respectivement. À VLOG nominal et PH+ de 4,23 V, marge théorique ≥47 mV avec pack 3 V et ≤−885 mV en inversion à 4,23 V, hors fuites. PH− peut atteindre 8,46 V. Prévoir mesure différentielle atténuée. Décharger BAT par 1 kΩ pour limiter aussi sa tension négative. Exiger moins de 250 µA de retour parasite total en inversion hors USB pour rester au-dessus de −0,3 V. Qualifier les fuites à chaud avant de retenir les SS14 du stock.
- **Retrait.** Dès PGOOD actif, même en attente de qualification CC, OFF force matériellement CE inactif et la grille basse, même si POL_OK reste haut. La Schottky permet encore l’appoint. Commander la grille via 150 Ω et rappel 100 kΩ seulement si POL_OK et (PGOOD inactif ou CHARGE ON autorisé). Exiger POL_OK avant CE. Vérifier sur émulateur les deux ordres, la disparition USB, la grille après retrait et BAT entre −0,3 et 5 V. Aucun échange rapide garanti. Attendre l’extinction hors USB avant remplacement. Le [banc historique](../simulations/inversion.cir) concerne un autre circuit.

## Sonde et signalisation

TS seul autoriserait potentiellement −1,8 à 55,9 °C. Fixer TS à 10 kΩ selon TI §9.3.6 et conditionner CE à deux seuils matériels indépendants du MCU ([TLV3704 fig. 8-1](../sources/tlv3704.pdf)). Alimenter le pont par REF3320, 10 kΩ en haut, CTN 10 kΩ B3435 en bas. DPDT à coupure avant fermeture sélectionnant les deux extrémités de la CTN ou d’une 10 kΩ en BYPASS. Ouverture, court-circuit, référence invalide ou transition doivent bloquer CE. Changer en OFF. Contrôler les contacts défaillants en B.

Seuils issus de la même référence, 17,4 kΩ et 4,99 kΩ sur pieds de 10 kΩ. Avec ponts ±0,1 %, R25 et B ±1 %, référence ≥2,03 V et budget de ±15 mV par seuil, modèle β donnant **6,8 à 9,3 °C au froid et 38,6 à 41,6 °C au chaud**. Viser des packs acceptant 0–45 °C. Confirmer courbe, contact thermique et inertie avant usage.

PGOOD et annonce valide commandent PWR fixe. Sur batterie seule, PWR clignote. FAULT prioritaire sur inversion, défaut CTN ou CHG à 2 Hz. Exclure les impulsions de détection de 250 ms (TI fig. 10-3/4). Qualifier CHG par le courant signé et l’historique. FULL exige CV observée, libération de CHG, courant ensuite nul et présence confirmée. Une pause thermique reste ambiguë. Dans le doute, éteindre FULL et les mesures incertaines. Calibrer zéro et gain avec émulateur et courant connu dans les deux sens.

## Achats et revue

**61 références, 136 pièces dont 34 LED, 13,81 à 60,70 CHF par carte.** Estimation partielle des fourchettes de la BOM au 18 décembre 2026, sans déduction du stock, hors port, PCB et taxes. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html), [INA226](https://www.aliexpress.com/item/1005013754658470.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). Aucune offre garantie, notamment TMUX1511PWR et TPS3808G30DBVR sans résultat exact confirmé. Passifs secondaires provisoires. Revue d’architecture uniquement, avec vérification électrique en B et essais sur émulateur avant toute batterie.
