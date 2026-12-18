# Li-CHARGER 1S — Architecture proposée

**Phase A en cours · 18 décembre 2026.** Principe de mesure du courant accepté ([ADR-024](../ADR.md)). 127 pièces dont 34 LED. Entrée USB 5 V conforme uniquement. Aucun essai matériel.

[Spécification](../SPEC.md) · [BOM provisoire](../BOM.csv) · [Broches du MCU](MCU.csv) · [Décisions](../ADR.md)

## Choix principaux

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](../sources/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec six [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c) et programmation UART. Prix de départ relevés chez LCSC de [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour le STM32F072RBT6. Vérifier le curseur et le démarrage UART sur prototype. |
| Mesure | Courant net par OPA1 du CH32 et shunt Kelvin 20 mΩ. Tension différentielle PH sur PA7 via le TLV9004 provisoire pour exclure la chute du retour. Objectifs après calibration ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. Deux canaux libres. Remplace deux registres, trois PMOS, leurs rappels et les 34 résistances LED. SDB rappelé bas au démarrage. |
| Mécanique | Essayer 95 × 85 mm, deux couches, quatre M3, refusion dessus. Réserver 60 × 12 mm au curseur sur les deux faces, loin de la puissance. Pogo au pas de 1,27 mm dans l’ordre GND, VLOG en mesure, TX, RX, BOOT0, NRST. |

## Charge et alimentation

**Consigne.** Le 74HC273 mémorise le code et le bit d’armement. Retour asynchrone à zéro sur défaut, perte USB ou passage sur OFF. Charger le registre en OFF après validation du code, avec impulsion dédiée sur PD0 (horloge interne). Interdire l’écriture en ON. OFF impose CE inactif par contact indépendant. Au reset du superviseur ou de l’IWDG, inhiber CE et effacer le registre. Exiger OFF sous USB valide puis ON pour réarmer. Valider l’ordre des signaux et les niveaux hors tension en B.

**ISET sur quatre bits.** 8,87 kΩ permanents. PB10, PB14, PB12 et PB13 (bits 0 à 3) pilotent via le registre deux voies [TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf) de 9,53 et 4,75 kΩ puis deux AO3400A de 2,40 et 1,20 kΩ. Additionner les conductances actives en parallèle. Avec I = 890 / R équivalente en ampères, 2 Ω par voie TMUX et 0,04 Ω par NMOS, les 16 codes donnent 100 à 1 493 mA par pas de 90 à 94 mA. Arrondir I-SET à la centaine de mA la plus proche, les 15 graduations sont accessibles. I-REAL reste indépendant.

Avec ±0,1 %, R reste entre 595,28 et 8 879 Ω (TI 590–8 900 Ω). Au facteur maximal de 975 A·Ω, le calcul atteint 1 638 mA avant ILIM. Le plafond repose sur ILIM. Vérifier en B la commutation, le reset et les transitoires.

## Mesure du courant et calibration

**I-REAL.** Adapter la mesure bidirectionnelle côté masse de [TI TIPD156, fig. 2](https://www.ti.com/lit/ug/tidu357a/tidu357a.pdf) avec OPA1 du [CH32V203, §2.5.22 et tableau 4-31](https://digi-electronics.oss-us-west-1.aliyuncs.com/pdf/33213/CH32V203K8T6-datasheet.pdf). Prendre les deux connexions de mesure directement sur le shunt. Le retour côté transistor est positif en charge. L’ADC seul ne verrait que 2 mV par graduation, soit 2,5 points à 3,3 V.

- PB11 (−) reçoit ce retour par 1 kΩ et la sortie PB1 par 30 kΩ. PB15 (+) reçoit VDDA par 62 kΩ et la masse Kelvin par 1 kΩ. PB1 sert de sortie OPA1 et d’entrée ADC9. ARM_REQ passe sur PA8. Toutes les nouvelles résistances sont à ±1 %.
- Sortie nominale en volts ≈ 31 × VDDA / 63 − 0,60 × I en ampères. À 3,3 V, zéro à 1,624 V et 60 mV par 100 mA, soit 1,34 mA par point. À ±1,5 A, chute de 30 mV et perte de 45 mW dans le shunt. Avec ±1 % et offset ±6 mV, sortie calculée de 0,20 à 2,50 V à VDDA = 2,7 V. Vérifier en B la plage de sortie réelle, la stabilité, les chemins parasites et les deux sens.

**Calibration UART de chaque carte.** Prévoir un script Python et les pads existants. Étalonner VREFINT avec VDDA mesuré au multimètre, puis suivre VDDA par le canal interne pour I-REAL, CC et la tension batterie. Inhiber charge et modes USB forts si la référence est invalide. Vérifier la dérive et l’erreur de lecture CC avant qualification USB.

1. Sous USB, CHARGE OFF et PH vide, moyenner 1 000 lectures stabilisées du zéro.
2. Avec un émulateur de batterie limité en courant et isolé, mesurer un courant de charge proche de 1 A au multimètre. Moyenner 1 000 lectures au même régime. Utiliser le courant mesuré et calculer le gain signé par différence des deux points à VDDA stable.
3. Enregistrer zéro, gain, VDDA et référence étalonnée en Flash. Relire après redémarrage. À VDDA constant, I = gain × (code − zéro). Quand VDDA varie, corriger l’échelle et contrôler la variation du zéro. L’offset initial peut représenter 300 mA avant correction. Vérifier à plusieurs courants, en décharge sur batterie émulée, sous USB et à chaud. Ne pas recalibrer le zéro en présence d’un courant inconnu.

## Alimentation

**USB-C 5 V par ADC.** [ST AN5225, fig. 3 et tableaux 6–7](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf#page=9). Une Rd de 5,1 kΩ ±1 % par CC vers GND, ESD conservée. Relier séparément CC1 à PA6 et CC2 à PB0 via deux voies du TMUX1511 (fig. 8-1, protection hors tension jusqu’à 3,6 V). Ouvrir ces voies jusqu’à stabilisation de VLOG. La fenêtre CTN matérielle alimente SAFE_OK et OPA1 mesure I-REAL. Les mesures ADC de CTN et ISET disparaissent, les points de test restent. Déduire la présence de la tension différentielle et du courant.

**Démarrage sans batterie.** Relier le port 5 V directement à IN du BQ et à l’entrée du TPS2553 de VBUS. Aucune limitation globale ni écrêtage par eFuse. Conserver les trois limiteurs de sortie. En amont, 1 µF au BQ et 100 nF au TPS2553, soit 1,1 µF nominaux sur les 10 µF du budget d’appel ([TI fig. 9-2 et 10-12](../sources/bq24074.pdf)). Vérifier le total réel et les retours en B. OUT alimente le LDO et le MCU.

EN1 fixé à GND, EN2 rappelé bas par 10 kΩ ([TI, tableau 7-2](../sources/bq24074.pdf)). CE rappelé haut depuis OUT avec commande à drain ouvert compatible OUT, LED et sorties externes bloquées au démarrage. LED éteintes, 24 mA de logique et pilote plus 0,08 mA de repos du LDO demandent environ 25 mA sur OUT, sous les 90 mA minimum disponibles. Vérifier les pointes en B.

| Annonce sur une seule CC, PGOOD actif | Commande du BQ | Courant USB estimé en régime établi |
|---|---|---|
| Démarrage, défaut ou mesure incertaine | EN2 bas, charge et VBUS externe coupées | BQ limité à 90–100 mA, auxiliaires en plus |
| 1,5 A | EN2 haut, ILIM 1,50 kΩ | ≤ 1 159 + 155 + 2 = 1 316 mA |
| 3 A | EN2 haut, ajouter 5,62 kΩ en parallèle | ≤ 1 468 + 155 + 2 = 1 625 mA |

Calcul avec 1 720 A·Ω, résistances à −1 %, 155 mA réservés pour VBUS et 2 mA pour les circuits hors BQ. SYS et 3V3 partagent ILIM. Sans annonce suffisante, limiter la logique et garder les sorties coupées sans batterie. Sur batterie seule ou en appoint avec annonce insuffisante, réactiver SYS, 3V3 et l’affichage après démarrage.

**Commande.** PD1 en GPIO après remappage, USB_REQ rappelé bas. Qualifier EN2 et EN du TPS2553 VBUS par USB_REQ, PGOOD et reset libéré. PC15 en drain ouvert, USB_3A_N rappelé haut puis inversé pour la branche 3 A. N’activer cette branche qu’après validation de 3 A. Exiger en plus l’armement et les sécurités pour CE. Toute perte USB efface l’armement et impose une nouvelle qualification.

Lire les deux CC toutes les 5 ms. Plages attendues 0,70–1,16 V et 1,31–2,04 V. Seuils 0,66 et 1,23 V, budget d’erreur cible ±30 mV. Accepter une hausse après 100 ms stables dans la plage attendue, revenir immédiatement au niveau sûr si doute, perte ou baisse. Viser un repli sous [60 ms, tSinkAdj](https://core-electronics.com.au/attachments/localcontent/USBType-CSpecR2_109804815f5.pdf#page=237). Utiliser uniquement l’IWDG du CH32, sur son oscillateur indépendant (§2.5.14 WCH). Viser 720 cycles LSI, soit 12 à 28,8 ms pour 60 à 25 kHz. L’activer avant toute autorisation et le rafraîchir après un cycle de contrôle complet, acquisition valide ou repli effectué. En B vérifier le délai total sur blocage, le reset des GPIO, la réinsertion USB et le démarrage en ROM. La surveillance dépend du MCU.

**Sorties continues visées, sans surintensité autorisée.** SYS variable, environ 4,4 V sous USB et tension pack moins pertes sur batterie, 350 mA ([TPS22950C fig. 10-1](https://www.ti.com/lit/ds/symlink/tps22950.pdf), 2,21 kΩ, seuil 380–620 mA). VBUS USB seul et 3V3 chacun 100 mA ([TPS2553 fig. 9-6](https://www.ti.com/lit/ds/symlink/tps2553.pdf), 210 kΩ, seuil 110–150 mA à valeur exacte). En B vérifier le maintien logique en court-circuit.

**LDO commun.** [AP2112K-3.3TRG1, schéma type p. 2 et caractéristiques p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf), 20 en stock à identifier. Relier VIN et EN à OUT interne avant la protection SYS, 1 µF céramique effectif de chaque côté. VLOG alimente la carte et le TPS2553 de sortie. À 300 mA, chute typique 125 mV, maximum 200 mV à 25 °C. Viser OUT ≥3,5 V pour réguler, hors chute du TPS2553. En dessous, la tension et la luminosité des LED bleues peuvent baisser. À 4,5 V et 159 mA, le LDO dissipe environ 0,19 W, soit +35 °C avec 184 K/W indicatifs. Contrôler l’échauffement près du BQ.

**Autonomie indicative.** À 3,7 V, 34 LED à 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA, LDO 0,08 mA et décharge BAT 3,7 mA donnent 62 mA. Sur 600 mAh utilisables, environ 9,7 h ou 16,5 h à 25 % de luminosité. Avec SYS et 3V3 au maximum et toutes les LED, environ 512 mA et 1,2 h. La capacité utilisable dépend du seuil d’arrêt et de la charge.

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 60 mA, courant soutenable estimé à 354 mA sous 5 V et 271 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- **Retour commuté.** [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html) adapté au Power Path. PH+ rejoint BAT directement. Drain de l’[AO3400A](../sources/AO3400A.pdf) sur PH−. Relier la source et l’anode de la SS14 d’amorçage au même côté du shunt, puis l’autre côté à GND. Cathode de cette diode sur PH−. Aucun retour de puissance ne doit contourner le shunt. Le NMOS ajoute jusqu’à 72 mV à 1,5 A et 25 °C. Conserver la seconde [SS14](../sources/ss12.pdf) de GND vers PH+ pour les excursions négatives.
- **Démarrage sans USB.** Garder les sorties et LED coupées. POL_OK commande le retour hors USB sans attendre le MCU ni la libération du reset. À 3,4 V pack, budgets de 0,50 V Schottky, 0,01 V shunt et 0,10 V BQ donnant 2,79 V en entrée du LDO (minimum 2,5 V). Avec 0,20 V de chute, VLOG estimé à 2,59 V pour amorcer le comparateur et la logique de grille. Après fermeture du NMOS, avec 0,05 V au lieu de 0,50 V, VLOG estimé à 3,04 V. Cible à vérifier à froid, la chute BQ sous 3 V sur BAT reste à mesurer. Démarrage à 3,0 V non garanti. Utiliser l’USB si nécessaire.
- **Batterie faible.** [TPS3808G30 fig. 8-1](https://www.ti.com/lit/ds/symlink/tps3808.pdf) sur VLOG, seuil descendant 2,79 V ±1,5 % (2,748 à 2,832 V), au-dessus des 2,7 V du pilote LED. Au reset, désactiver charge, sorties et LED. Contrôler au banc les creux et redémarrages sous charge, la précision ADC et la commutation de grille. Un arrêt anticipé reste possible. Le superviseur ne déconnecte pas la batterie.
- **Polarité.** [TLV7011](../sources/tlv7011.pdf) sur VLOG, IN+ à PH+/2 par deux 100 kΩ. IN− reliée à PH−, PH+, GND et VLOG par 100 kΩ, 30 kΩ, 31,6 kΩ et 1 MΩ respectivement. À VLOG nominal et PH+ de 4,23 V, marge théorique ≥47 mV avec pack 3 V et ≤−885 mV en inversion à 4,23 V, hors fuites. PH− peut atteindre 8,46 V. Prévoir mesure différentielle atténuée. Décharger BAT par 1 kΩ pour limiter aussi sa tension négative. Exiger moins de 250 µA de retour parasite total en inversion hors USB pour rester au-dessus de −0,3 V. Qualifier les fuites à chaud avant de retenir les SS14 du stock.
- **Retrait.** Dès PGOOD actif, même en attente de qualification CC, OFF force matériellement CE inactif et la grille basse, même si POL_OK reste haut. La Schottky permet encore l’appoint. Commander la grille via 150 Ω et rappel 100 kΩ seulement si POL_OK et (PGOOD inactif ou CHARGE ON autorisé). Exiger POL_OK avant CE. Vérifier sur émulateur les deux ordres, la disparition USB, la grille après retrait et BAT entre −0,3 et 5 V. Aucun échange rapide garanti. Attendre l’extinction hors USB avant remplacement. Le [banc historique](../simulations/inversion.cir) concerne un autre circuit.

## Sonde et signalisation

TS seul autoriserait potentiellement −1,8 à 55,9 °C. Fixer TS à 10 kΩ selon TI §9.3.6 et conditionner CE à deux seuils matériels indépendants du MCU ([TLV3704 fig. 8-1](../sources/tlv3704.pdf)). Alimenter le pont par VLOG, 10 kΩ en haut, CTN 10 kΩ B3435 en bas. DPDT à coupure avant fermeture sélectionnant les deux extrémités de la CTN ou d’une 10 kΩ en BYPASS. Ouverture, court-circuit, VLOG hors plage ou transition doivent bloquer CE. Changer en OFF. Contrôler les contacts défaillants en B.

Alimenter aussi les deux seuils par VLOG, avec 17,4 et 4,99 kΩ sur pieds de 10 kΩ. La tension commune s’annule dans le rapport des ponts. Pour VLOG ≥2,7 V, ponts ±0,1 %, R25 et B ±1 % et budget ±15 mV par seuil, le modèle β donne **7,0 à 9,1 °C au froid et 38,9 à 41,3 °C au chaud**. À 3,3 V, dissipation maximale de la CTN de 0,27 mW au voisinage de 10 kΩ. Vérifier autoéchauffement, courbe, contact et inertie pour les packs 0–45 °C.

PGOOD et annonce valide commandent PWR fixe. Sur batterie seule, PWR clignote. FAULT prioritaire sur inversion, défaut CTN ou CHG à 2 Hz. Exclure les impulsions de détection de 250 ms (TI fig. 10-3/4). Qualifier CHG par le courant signé et l’historique. FULL exige CV observée, libération de CHG, courant ensuite nul et présence confirmée. Une pause thermique reste ambiguë. Dans le doute, éteindre FULL et les mesures incertaines. Calibrer zéro et gain avec émulateur et courant connu dans les deux sens.

## Points ouverts avant transmission à la phase B

- [Commande de charge, §2 et §6](../SPEC.md#6-batterie-et-protections). Établir les équations de SAFE_OK, de CE et de l’effacement du 74HC273. Distinguer l’impulsion ON → OFF du maintien en OFF qui doit permettre un nouveau réglage. Affecter les portes 74HC08 et 74HC14 et confirmer comment CE est tiré bas.
- [Tension batterie, §2](../SPEC.md#mesures-et-affichage). Confirmer la chaîne PH+ et PH− vers PA7, l’utilité du TLV9004 et la plage en inversion. La BOM ne détaille pas encore ce pont. Vérifier la faisabilité en A avant de finaliser les passifs en B.

## Achats et revue

**57 références, 127 pièces dont 34 LED, 11,10 à 51,00 CHF par carte.** Estimation partielle des fourchettes de la BOM au 18 décembre 2026, sans déduction du stock, hors port, PCB et taxes. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). Aucune offre garantie, notamment TMUX1511PWR et TPS3808G30DBVR sans résultat exact confirmé. Prix des nouvelles résistances estimés par famille. Passifs provisoires, notamment le pont de mesure différentielle à finaliser. Revue d’architecture uniquement, avec vérification électrique en B et essais sur émulateur avant toute batterie.
