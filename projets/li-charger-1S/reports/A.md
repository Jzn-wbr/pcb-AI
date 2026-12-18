# Li-CHARGER 1S — Architecture proposée

**Phase A à valider · 18 décembre 2026.** Proposition simplifiée de 145 pièces au lieu de 215, avec les 34 LED et les trois sorties. Protection inverse proposée, à qualifier. Aucun essai matériel.

[Spécification](../SPEC.md) · [BOM provisoire](../BOM.csv) · [Broches du MCU](MCU.csv) · [Décisions](../ADR.md)

## Choix principaux

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](../sources/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec six [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c) et programmation UART. Prix de départ relevés chez LCSC de [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour le STM32F072RBT6. Vérifier le curseur et le démarrage UART sur prototype. |
| Mesure | [INA226](https://www.ti.com/lit/ds/symlink/ina226.pdf) fig. 8-1 et shunt Kelvin 10 mΩ, plage ±8,19 A. Mesure différentielle aux bornes PH pour exclure les pertes du retour. Cibles après calibration ±20 mV et ±20 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. Deux canaux libres. Remplace deux registres, trois PMOS, leurs rappels et les 34 résistances LED. SDB rappelé bas au démarrage. |
| Mécanique | Essayer 95 × 85 mm, deux couches, quatre M3, refusion dessus. Réserver 60 × 12 mm au curseur sur les deux faces, loin de la puissance. Pogo au pas de 1,27 mm dans l’ordre GND, VREF en mesure, TX, RX, BOOT0, NRST. |

## Charge et alimentation

**Consigne.** Le 74HC273 mémorise le code et le bit d’armement. Retour asynchrone à zéro sur défaut, perte USB ou passage sur OFF. Charger le registre en OFF après validation du code, avec impulsion dédiée sur PD0 (horloge interne). Interdire l’écriture en ON. Garder contact CE indépendant, superviseur et watchdog. Valider l’ordre des signaux et les niveaux hors tension en B.

ISET permanent de 8,87 kΩ. Un [TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf) commande 19,6 / 9,76 / 4,87 / 2,49 kΩ et un AO3400A commute 1,24 kΩ. Avec 890 / R en ampères et 2 Ω typiques par voie du TMUX, 32 codes donnent environ 100 à 1 494 mA. Avec ±0,1 %, R équivalente reste entre 594,7 et 8 879 Ω, dans les 590–8 900 Ω TI. Le calcul haut avant ILIM atteint 1 640 mA. Conserver ILIM et contrôler les transitoires contre la limite de 1,5 A.

**USB-C 5 V.** Reprendre [STUSB4500L fig. 9 et table 4](../sources/stusb4500l.pdf), CCxDB reliés aux CCx. Rappels des trois signaux actifs bas sur 3,3 V auxiliaire. Quatre NOR décodent Rp et VBUS_EN_SNK. [eFuse fig. 58](https://www.ti.com/lit/ds/symlink/tps2595.pdf) à 1 kΩ, environ 2 A, rampe 22 nF. Le budget permanent repose sur ILIM du BQ et le limiteur VBUS.

| Annonce | ILIM, EN2 haut et EN1 bas | Total permanent estimé au maximum |
|---|---|---|
| Défaut ou annonce absente | eFuse coupée, 5 V externe coupé | Auxiliaire seul, enveloppe 20 mA. Batterie autonome si présente |
| 1,5 A | 1,50 kΩ | 1 159 + 155 + 20 = 1 334 mA |
| 3 A | 1,50 kΩ en parallèle avec 5,62 kΩ | 1 468 + 155 + 20 = 1 643 mA |

Calcul avec 1 720 A·Ω, résistances à −1 %, VBUS arrondi avec marge. SYS, convertisseur et charge partagent déjà ILIM. Au déclassement, retirer directement la branche 5,62 kΩ, couper l’entrée si annonce insuffisante et réinitialiser l’armement à la perte USB. En B vérifier les délais, l’appel initial, les retours et le découplage avant eFuse. Alimentation conforme 5 V uniquement, l’écrêtage typique à 5,7 V ne garantit pas les 5,5 V de fonctionnement du TPS2553.

**Sorties continues visées, sans surintensité autorisée.** SYS variable, environ 4,4 V sous USB et tension pack moins pertes sur batterie, 350 mA ([TPS22950C fig. 10-1](https://www.ti.com/lit/ds/symlink/tps22950.pdf), 2,21 kΩ, seuil 380–620 mA). VBUS USB seul et 3V3 chacun 100 mA ([TPS2553 fig. 9-6](https://www.ti.com/lit/ds/symlink/tps2553.pdf), 210 kΩ, seuil 110–150 mA à valeur exacte). En B vérifier le maintien logique en court-circuit.

**Autonomie indicative.** À 3,1 V et 80 % de rendement, 34 LED à 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA et décharge BAT de 3,1 mA donnent environ 81 mA, soit 7,4 h sur 600 mAh. À 25 % de luminosité, environ 13 h. Avec SYS et 3V3 chargés au maximum et toutes les LED, environ 564 mA et 1,1 h. Prévoir un pack supportant aussi les pointes et la dispersion de charge. Vérifier les LED bleues à 3,3 V.

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 60 mA, courant soutenable estimé à 354 mA sous 5 V et 271 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- **Retour commuté.** [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html) adapté au Power Path. PH+ rejoint BAT par 10 mΩ. [AO3400A](../sources/AO3400A.pdf) source GND, drain PH− isolé, chute à 1,5 A de 72 mV à 48 mΩ et 25 °C. Deux [SS14](../sources/ss12.pdf) anodes GND, cathodes respectives PH− pour l’amorçage et PH+ pour limiter les excursions négatives.
- **Démarrage sans USB.** Garder sorties et LED désactivées jusqu’à stabilisation. À 3 V, budget de 0,50 V pour la Schottky à 25 °C, 0,01 V pour le shunt et 0,10 V pour le BQ, soit 2,39 V contre 2,0 V requis au démarrage du [TPS63031 fig. 6](../sources/tps63031.pdf). Estimation conditionnelle, la chute BQ est spécifiée au-dessus de 3 V sur BAT. Vérifier à froid et sous charge.
- **Polarité.** [TLV7011](../sources/tlv7011.pdf) sur VLOG, IN+ à PH+/2 par deux 100 kΩ. IN− reliée à PH−, PH+, GND et VLOG par 100 kΩ, 30 kΩ, 31,6 kΩ et 1 MΩ respectivement. À PH+ de 4,23 V, marge théorique ≥47 mV avec pack 3 V et ≤−885 mV en inversion à 4,23 V, hors fuites. PH− peut atteindre 8,46 V. Prévoir mesure différentielle atténuée. Décharger BAT par 1 kΩ pour limiter aussi sa tension négative. Exiger moins de 250 µA de retour parasite total en inversion hors USB pour rester au-dessus de −0,3 V. Qualifier les fuites à chaud avant de retenir les SS14 du stock.
- **Retrait.** Sous USB valide, OFF force matériellement CE inactif et la grille basse, même si POL_OK reste haut. La Schottky permet encore l’appoint. Commander la grille via 150 Ω et rappel 100 kΩ seulement si POL_OK et (USB invalide ou CHARGE ON autorisé). Exiger POL_OK avant CE. Vérifier sur émulateur les deux ordres, la disparition USB, la grille après retrait et BAT entre −0,3 et 5 V. Aucun échange rapide garanti. Attendre l’extinction hors USB avant remplacement. Le [banc historique](../simulations/inversion.cir) concerne un autre circuit.

## Sonde et signalisation

TS seul autoriserait potentiellement −1,8 à 55,9 °C. Fixer TS à 10 kΩ selon TI §9.3.6 et conditionner CE à deux seuils matériels indépendants du MCU ([TLV3704 fig. 8-1](../sources/tlv3704.pdf)). Alimenter le pont par REF3320, 10 kΩ en haut, CTN 10 kΩ B3435 en bas. DPDT à coupure avant fermeture sélectionnant les deux extrémités de la CTN ou d’une 10 kΩ en BYPASS. Ouverture, court-circuit, référence invalide ou transition doivent bloquer CE. Changer en OFF. Contrôler les contacts défaillants en B.

Seuils issus de la même référence, 17,4 kΩ et 4,99 kΩ sur pieds de 10 kΩ. Avec ponts ±0,1 %, R25 et B ±1 %, référence ≥2,03 V et budget de ±15 mV par seuil, modèle β donnant **6,8 à 9,3 °C au froid et 38,6 à 41,6 °C au chaud**. Viser des packs acceptant 0–45 °C. Confirmer courbe, contact thermique et inertie avant usage.

PGOOD et annonce valide commandent PWR fixe. Sur batterie seule, PWR clignote. FAULT prioritaire sur inversion, défaut CTN ou CHG à 2 Hz. Exclure les impulsions de détection de 250 ms (TI fig. 10-3/4). Qualifier CHG par le courant signé et l’historique. FULL exige CV observée, libération de CHG, courant ensuite nul et présence confirmée. Une pause thermique reste ambiguë. Dans le doute, éteindre FULL et les mesures incertaines. Calibrer zéro et gain avec émulateur et courant connu dans les deux sens.

## Achats et revue

**65 références, 145 pièces dont 34 LED, 17,69 à 72,05 CHF par carte.** Estimation partielle des fourchettes de la BOM au 18 décembre 2026, sans déduction du stock, hors port, PCB et taxes. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html), [INA226](https://www.aliexpress.com/item/1005013754658470.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). Aucune offre garantie, notamment STUSB4500LQTR et TMUX1511PWR sans résultat exact confirmé. Passifs secondaires provisoires. Revue d’architecture uniquement, avec vérification électrique en B et essais sur émulateur avant toute batterie.
