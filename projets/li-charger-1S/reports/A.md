# Li-CHARGER 1S — Architecture pour le schéma

> **A13 · validée le 22 décembre 2026 sur `90b65e6` pour deux ou trois montages sur cinq PCB.** Réouverture après E8 (`1097c54`). Le [schéma B12](../kicad/li-charger-1S.kicad_sch) applique A13. Le [PCB C7](C.md) reprend B12. Les exports E8 ne conviennent plus. Conserver le [brochage](MCU.csv), les prises Kelvin et les contraintes de [D2](D.md).

**Périmètre.** Deux CI principaux (chargeur et MCU), trois auxiliaires (pilote LED, LDO et comparateur autonome avant le MCU), une protection ESD à diodes. Aucun changement de fonction. La [BOM](../BOM.csv) affecte chaque passif à ses repères. Les valeurs sont celles des étiquettes du [stock](../../../STOCK.csv), sans mesure physique.

Lire [SPEC.md](../SPEC.md) et [ADR-053 accepté](../ADR.md). Voir les [contrôles B12](B.md) et transmettre les conversions au firmware.

## Choix principaux

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](https://www.ti.com/lit/ds/symlink/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec deux OPA, UART et cinq [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c). Repérage LCSC [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour STM32F072RBT6. |
| Mesure | Courant net par OPA1 du CH32 et shunt Kelvin 20 mΩ. Tension différentielle PH+ − PH− par OPA2 et ADC4. Objectifs après calibration ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. PB6/PB7 avec 4,7 kΩ vers VLOG, PA15 vers SDB rappelé bas. Les 34 LED dépassent les GPIO libres. Un seul pilote assure leur courant. |
| Mécanique | Reprendre le contour et les interfaces de [C6](C.md), deux couches, tactile réservé sur toutes les couches. Pogo au pas de 1,27 mm dans l’ordre GND, VLOG en mesure, TX, RX, BOOT0, NRST. |

## MCU, programmation et affichage (§2 à 4)

- [WCH §2.5.2 et §2.5.22](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). VLOG vers VBAT du MCU, VDD, VDD_IO et VDDA, VSSA/VSS à GND. Quatre 100 nF locaux dont VDDA. Horloge interne, remapper PD0/1, réserver PA13/14 au débogage. Alterner ADC et TKEY PA0/1/2/3/5, OPA maintenus. Interpoler le centre de pression selon §2.
- **Boot.** BOOT0 (44) vers GND par une 10 kΩ 0603 à ±1 % dédiée pour démarrer sur Flash. PB2/BOOT1 (20) vers GND par R56 de 5,1 kΩ ±1 %. PB2 commande ISET2 après démarrage. Pour la ROM, USB présent et CHARGE OFF, lever BOOT0 à VLOG au reset. USART1 PA9 TX et PA10 RX croisés, 3,3 V, haute impédance hors tension. VLOG en mesure seule. Sous Debian, [wchisp en série](https://github.com/ch32-rs/wchisp/blob/main/README.md) pour identifier, écrire et vérifier. Relâcher BOOT0 puis reset.
- VLOG vers pilote et anodes, 2,2 µF + 100 nF locaux, REXT 75 kΩ vers GND. Avec la permutation demandée en [ADR-046](../ADR.md), utiliser [LED.csv](LED.csv) pour activer D4–18 par tension croissante et D19–33 par courant croissant. Les sorties OUT1–30 alternent entre les deux barres. OUT31–34 conservent PWR/CHG/FULL/FAULT et 35–36 restent libres. SDB rappelé à GND par 33 kΩ. Vérifier la luminosité à 1 mA, surtout bleu et vert, VCC minimum 2,7 V.

## Charge et commandes (§2, §4 et §6)

**Alimentation et découplage.** [TI §7 et §10.2.2.5, fig. 10-12](https://www.ti.com/lit/ds/symlink/bq24074.pdf), VSS et pad à GND. C2/C3/C4 sur BAT et C5/C6/C7 sur OUT donnent chacun 3 × 10 µF X5R. C1 (IN), C8 (OUT), C9 (VLOG) et C15 (pilote) deviennent des 2,2 µF X5R 16 V 0603, compatibles en diélectrique avec le [LDO, p. 2](https://www.diodes.com/datasheet/download/AP2112.pdf). C10–14 et C16 restent à 100 nF X7R (50 V). Toutes les capacités nominales de E8 sont conservées.

**Condition de montage.** À +10 % et +15 %, BAT ≤37,95 µF et OUT avec C8 ≤40,74 µF, sous 47 µF. À −10 % et −15 %, viser une rétention pondérée après polarisation et vieillissement ≥21 % sur les trois pièces de chaque rail (30 × 0,90 × 0,85 × 0,21 = 4,82 µF) et ≥60 % sur chaque 2,2 µF pour tenir 1 µF. Ces facteurs servent au tri. Mesurer au pont LCR avec polarisation, incertitude comprise, de 0 à 4,5 V pour BAT/OUT, 5,5 V pour IN et 3,4 V pour VLOG, sur la plage thermique d’emploi. Exiger 4,7–47 µF par rail et ≥1 µF par C1/8/9/15. Vérifier aussi les pointes sur les 10 µF désormais limités à 6,3 V (marge de 1,8 V à 4,5 V). Sans preuve, bloquer le montage et revenir aux références documentées de [B11](B.md) avec révision des empreintes avant fabrication.

**MSS22D18 CMS, levier 2 mm.** Trois DPDT. Affichage sur PB13 (SW3.5) avec rappel haut interne, I-REAL à GND, I-SET ouvert, premier pôle libre. Vérifier communs et coupure avant fermeture du lot.

**CE actif bas.** CE → deux AO3400A en série (drains côté CE, grilles POL_OK puis PA8 ARM_REQ) → CHARGE pôle 1 ON → GND. PC15 lit ce dernier nœud, bas en ON. OFF ouvre physiquement le trajet. Armer seulement si USB, polarité, présence, TS et réarmement valides.

**RAM.** Code 0 au reset, perte USB et front ON → OFF. Balayage neuf seulement en OFF + I-SET. Geler en ON. Retirer ARM_REQ avant repli. PGOOD_N sur PB12/BKIN et PC13, TIM1 CH1 PA8, BKE/BKP/OSSI actifs, AOE et OIS1 nuls. PB13 réservé à SW3, CH1N désactivé. Le blocage du cœur ne libère pas ses sorties. Après perte USB, exiger OFF observé sous USB valide puis ON. Réarmement logiciel à tester aussi sur retour USB rapide avec MCU bloqué.

**ISET.** R20 = 8,66 kΩ entre ISET et GND. Quatre branches depuis ISET vers les drains Q13–16 dans l’ordre des bits, R21 = 10 kΩ, R22 = 4,7 kΩ, R23 = 2,43 kΩ, R24 = 1,21 kΩ. Sources à GND, grilles PD0/PB4/PB2/PB3. Changer les bits uniquement CE haut. Reset 0000.

[TI §8 et équation 2](https://www.ti.com/lit/ds/symlink/bq24074.pdf). Additionner les conductances actives et multiplier par 890 AΩ. Codes 0 à 15 en mA arrondis, **103, 192, 292, 381, 469, 558, 658, 747, 838, 927, 1 028, 1 117, 1 205, 1 294, 1 394, 1 483**. Pour 100 à 1 500 mA par 100, utiliser 0–5 puis 7–15 (écart maximal 47 mA). Au passage 7→8, 728 mA minimum contre 652 mA maximum hors branche permanente, à ±1 %. Écart de −2 mA à pleine échelle face à E8. R équivalente entre 594,16 et 8 746,6 Ω contre 590–8 900 Ω permis, en négligeant RDS(on) pour le courant maximal. 975/594,16 ≈ 1,64 A théoriques avant ILIM. Au reset, 797/8 746,6 à 975/8 573,4 donnent 91–114 mA. Une branche commutée ouverte réduit la consigne, un bit bloqué haut l’augmente. Vérifier les valeurs hors tension, une ouverture de R20 ou un pont de brasure peut sortir du domaine TI.

## Mesures et calibration

**I-REAL.** [TI TIPD156, fig. 2](https://www.ti.com/lit/ug/tidu357a/tidu357a.pdf) adapté à OPA1 du [CH32V203, §2.5.22 et tableau 4-31](https://digi-electronics.oss-us-west-1.aliyuncs.com/pdf/33213/CH32V203K8T6-datasheet.pdf). Shunt Kelvin positif côté NMOS en charge.

- PB11 (−) reçoit ISENSE_P par R28 680 Ω et PB1 par R29 18 kΩ. PB15 (+) reçoit VDDA par R30 100 kΩ et GND Kelvin par R31 1,8 kΩ. PB1 sortie OPA1 et ADC9.
- Avec g = 18/0,68, PB1 ≈ (1 + g) × VDDA × 1,8/101,8 − g × 0,020 × I en A. À 3,3 V, zéro 1,603 V et pente −0,5294 V/A, soit 1,52 mA par point au lieu de 1,34. À 1,5 A, shunt 30 mV et 45 mW. À 2,7 V, extrêmes des rapports ±1 % par pièce, shunt ±1 %, offset ±6 mV, sortie de 0,313 à 2,350 V pour ±1,5 A. Vérifier la dérive de zéro sous 15,9 mV en sortie pour ±30 mA si erreur de gain nulle.

**Calibration UART par carte.** Étalonner VREFINT contre VDDA mesurée. Si invalide, interdire la charge et le courant USB élevé.

Moyenner 1 000 lectures par point à VDDA stable, zéro sous USB en OFF sans batterie, puis environ 1 A mesuré au multimètre sur émulateur isolé. Enregistrer zéro, gain signé et VDDA en Flash. Corriger la variation de VDDA et vérifier en décharge. Offset initial équivalent à 312 mA environ au pire.

**Tension.** [TI SBOA092B, schéma « Difference Amplifier », p. 74](https://www.ti.com/lit/an/sboa092b/sboa092b.pdf#page=74) via [OPA2 du CH32V203, table 4-31 et brochage](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). Prises au PH, résistances 1 %.

- BAT (PH+) → R34 120 kΩ → PB14 (+) → R35 33 kΩ → GND.
- PH− → R32 120 kΩ → PB10 (−). R33 33 kΩ de PA4 à PB10, R36 4,7 kΩ de PA4 à GND. Garder PA4 analogique.
- PA4 ≈ (PH+ − PH−) × 33/120, soit 0,825–1,238 V pour 3–4,5 V. À VDDA 3,3 V, 34 points par 100 mV contre 42 en E8. Charge minimale 0,99 × (4,7 ∥ 33) = 4,073 kΩ > 4 kΩ. Ne pas charger TP14 à basse impédance. À 4,5 V, environ 263 µA dans R36 et 8,1 µA dans R33.

Calibrer pente et offset à 3,2 et 4,2 V entre PH+ et PH−. Offset initial jusqu’à 29 mV ramené au pack. À ±1 %, erreur résiduelle possible de 32 mV/V de déplacement commun. Vérifier la cible en OFF sous USB.

En inversion à VDD nul, PA4 flottante, 9,5 × 4,747/(153 × 0,99 + 4,747) = 0,289 V au pire résistif contre 0,277 V en E8, sous la limite de 0,30 V. PB10 ≤2,31 V au même stimulus. À PH− = 8,46 V, PA4 flottante ≤0,258 V ou moins de 56 µA à absorber si basse. Maintenir 120 kΩ pour ne pas amplifier les erreurs de fuite (167 nA consomment 20 mV). Avec 100 kΩ et 33 kΩ, PA4 atteindrait 0,331 V à 9,5 V. Contrôler fuites, injection et dérive en température. Seul POL_OK décide de la polarité.

## USB et alimentation (§3 et §5)

- **TYPE-C-31-M-12.** 5 V vers IN (C1, 2,2 µF) et branche VBUS. D+/D− et SBU libres. [TI fig. 9-2 et tableau 7-2](https://www.ti.com/lit/ds/symlink/bq24074.pdf). EN1 à GND, EN2 bas au reset, 90–100 mA pour environ 25 mA de logique. LED et sorties coupées. PGOOD/CHG → PC13/14.
- [ST AN5225 fig. 3, tableaux 6–7](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf#page=9). [TPD2E2U06](https://www.ti.com/product/TPD2E2U06) au port sur CC1/2 vers GND. Chaque CC → 5,1 kΩ vers GND et 43 kΩ vers PA6/PB0 puis 100 kΩ à GND. Rd ≈ 5,1 ∥ 143 = 4,924 kΩ (4,875–4,974 kΩ à ±1 %, dans 5,1 kΩ ±10 %). ADC ×1,43, seuils 0,66/1,23 V, marge brute 40 mV aux frontières 0,61/0,70 et 1,16/1,31 V au moins, à partager entre erreur et bruit. Acquisition longue, calibrer chaque voie. Hors VLOG, moins de 48 µA sous 2,04 V par 43 kΩ au nominal (47,93 µA à −1 %).
- **USB_REQ** (PB8) → EN2 et VBUS externe si PGOOD_N bas et une seule CC qualifiée 1,5 ou 3 A. ILIM 1,8 kΩ à GND, ajouter en parallèle R8 = 3,48 kΩ puis AO3400A à GND sur annonce 3 A seulement (PB9 USB_3A). Limites BQ 966/1 465 mA maximum (1 720 A·Ω, −1 %), typique haute 1,36 A avant charges. RILIM minimale 1,174 kΩ > 1,1 kΩ. Ajouter 102 mA hors BQ dont 100 mA VBUS.
- **Repli.** Annonce ambiguë ou par défaut → USB_REQ, USB_3A et ARM_REQ bas. SYS et 3V3 externes seulement avec batterie utilisable ou USB qualifié. Lire toutes les 5 ms, monter après 100 ms stables, réduire immédiatement. Armer IWDG avant activation, 720 cycles LSI visés (12–28,8 ms), rafraîchir après contrôle. Vérifier [tSinkAdj de 60 ms](https://core-electronics.com.au/attachments/localcontent/USBType-CSpecR2_109804815f5.pdf#page=237).
- **Rappels ±1 %.** R42–44 à 7,5 kΩ entre grille et source des PMOS. R46 et R48 à 12 kΩ vers GND pour USB_3A_SEL et LOAD_EN, R47 et R49 à 10 kΩ pour USB_REQ et ARM_REQ. R50 à 10 kΩ vers SYS_RAW pour CE. R51–53 à 12 kΩ vers VLOG pour PGOOD_N, CHG_N et CHARGE_ON_N (≤0,29 mA chacune sous 3,4 V, sorties U1 spécifiées à 5 mA). R54/55/57 à 7,5 kΩ et R56 à 5,1 kΩ vers GND. R45 reste absente. R41 à 33 kΩ pour SDB. Pour 10 µA de fuite hypothétique, 12,12 kΩ donnent 121 mV. Contrôler les états au reset, notamment PB4, la descente de PB2 avant libération de NRST et les coupures de sortie.

### Sorties par MOSFET et PTC

[TI SLVA716A fig. 16](https://www.ti.com/lit/an/slva716a.pdf#page=10). Chaque rail → [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) source côté rail → PTC → barrette CMS 1×2 (1 positif, 2 GND). VBUS utilise deux PMOS tête-bêche à sources communes. Par branche, un AO3400A tire les grilles à GND sur USB_REQ pour VBUS ou PD1 LOAD_EN pour SYS et 3V3 après stabilisation. Aucune alimentation externe des sorties.

| Sortie et PTC [Littelfuse 1206L](https://www.littelfuse.com/assetdocs/littelfuse-ptc-1206l-datasheet?assetguid=2b6a1515-d4ee-4c83-8bd4-152b4901b8f5) | Usage continu visé | Maintien à 40 °C | Déclenchement à 20 °C | Chute estimée à la charge visée |
|---|---:|---:|---:|---:|
| VBUS 5 V, 020YR | 100 mA | 170 mA | 420 mA | 0,28 V |
| VLOG 3,3 V, 035YR | 100 mA | 300 mA | 750 mA | 0,13 V |
| SYS variable, 050YR | 350 mA | 420 mA | 1 A | 0,28 V |

Chutes avec R1max et 85 mΩ par PMOS à 25 °C. SYS interne 4,3–4,5 V sous USB régulé, sinon tension cellule moins retour et BQ (jusqu’à 100 mV à 1 A pour BAT >3 V). Aucune pointe garantie.

**LDO.** [AP2112K-3.3TRG1, schéma type p. 2 et caractéristiques p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf) crée le 3,3 V absent du BQ. VIN et EN sur OUT avant protection SYS, 1 µF effectif de chaque côté. VLOG alimente carte et branche 3V3. Viser OUT ≥3,5 V. À 4,5 V et 171 mA, 0,205 W soit +38 °C à 184 K/W.

**Autonomie à 3,7 V.** 34 LED × 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA, LDO 0,08 mA et BAT 3,7 mA ≈ 62 mA avant rappels. Provision pessimiste de 12 mA pour les commandes et ponts. À 3,4 V et −1 %, R51–53 ≤0,86 mA ensemble, R46–49 et R54–57 ≤3,32 mA, bus I²C bas ≤1,47 mA. Les trois rappels PMOS et CE demandent ensemble moins de 2,27 mA à 5,5/4,5/3,4 V et OUT à 4,5 V. Pour 600 mAh utiles, environ 8,1 h à pleine luminosité, 12,4 h à 25 % et 1,15 h avec SYS et 3V3 chargés (524 mA). Mesurer le courant propre réel. Sous USB100, avant activation LED et sorties, même 25 + 12 mA laissent 53 mA sur 90 mA hors transitoires.

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 74 mA, courant soutenable estimé à 349 mA sous 5 V et 264 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html). PH+ sur BAT. PH− au drain [AO3400A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf), source → shunt → GND. Chute NMOS ≤72 mV à 1,5 A et 25 °C. [SS14](https://www.vishay.com/docs/88746/ss12.pdf) d’amorçage anode à la source, cathode PH−. Seconde SS14 anode GND, cathode PH+, sans garantie à elle seule de tenir BAT ≥−0,3 V.
- Sans USB, à 3,4 V pack, amorçage estimé à 2,79 V avant LDO (SS14 0,50 V, shunt 10 mV, BQ 0,10 V). Démarrage à 3 V non garanti.
- CH32 PVD 101, descente typique 2,96 V, remontée 3,05 V. Sous alerte, désarmer charge, sorties et LED. Le reset peut attendre 1,9 V. La protection du pack ne garantit pas 3 V sur VLOG.
- [TLV7011 §6 et §7.4](https://www.ti.com/lit/ds/symlink/tlv7011.pdf) alimenté par VLOG, C10 100 nF, autonome dès 1,6 V dans sa plage de mode commun. IN+ à BAT/2 (R11/R12 100 kΩ). IN− vers PH−/BAT/GND/VLOG par R15/16/17/18 de 75/33/33/1 000 kΩ. Calculer IN− par moyenne pondérée des quatre tensions par 1/R. À BAT 4,23 V, PH− 1,23 V et VLOG 3,4 V, IN+ − IN− ≥100 mV à ±1 %. En inversion PH− 8,46 V et VLOG nul, écart ≤−1,05 V, IN− ≤3,25 V. Les entrées tolèrent 5,5 V au démarrage, la décision exige un mode commun valide. Réserver offset et hystérésis (8 + 15 mV aux conditions TI). Impédance IN+ de 50 kΩ, 100 nA de fuite déplaceraient le seuil de 5 mV. Vérifier les rampes et la propreté. BAT → R10 1 kΩ → GND.
- POL_OK → PB5 et 4,7 kΩ vers grille retour, rappel bas 100 kΩ. Un AO3400A la tire à GND en OFF sous USB. Source à GND, drain sur la grille retour. Grille d’inhibition rappelée bas par 51 kΩ, commun du pôle 2 CHARGE, OFF à VBUS brut, ON libre. Changer en OFF, attendre extinction hors USB.

## Sonde et signalisation

[BQ24074 §9.3.6](https://www.ti.com/lit/ds/symlink/bq24074.pdf). Commun des deux pôles NTC sur TS et GND respectivement. Paire ON vers la quatrième barrette avec CTN 10 kΩ B3435, paire BYPASS vers 10 kΩ. Sélection en OFF.

R26 51 kΩ entre TS et PA7, R27 33 kΩ vers GND. TI §8.5 donne 72–78 µA sous entrée valide. Sonde ouverte, même à 2,2 V, le pont absorbe ≤26,5 µA hors injection. Court-circuit, TS tombe à zéro. BYPASS ≈0,67 V. Vérifier aussi à VLOG nul (PA7 à vide ≤0,88 V pour TS 2,2 V, contrôler VDD + 0,3 V). Le BQ garde ses propres seuils.

Avant et pendant charge, imposer 0,48–1,20 V sur la reconstruction PA7 × 84/33. Avec NTC 10 kΩ B3435, V(PA7) = I_TS × R27 × R_NTC / (R26 + R27 + R_NTC). Inverser puis utiliser 1/T = 1/298,15 + ln(R_NTC/R25°C)/B. Aux bornes ±1 % sur R, R25°C et B, courant TI et ±35 mV d’erreur ramenée à TS avant dispersion du pont, coupure froide entre 5,6 et 11,1 °C, chaude entre 30,8 et 39,1 °C. Vérifier cette erreur après calibration, la courbe réelle, le contact thermique et les limites de la cellule. Toute lecture invalide interdit ARM_REQ.

PWR fixe sous USB qualifié, clignotant sur batterie seule. Présence indicative par POL_OK et tension différentielle plausible stable, puis courant et historique. Doute en ON → désarmer jusqu’à OFF puis ON. Éteindre mesures et FULL, conserver I-SET en OFF.

| Observation | Décision |
|---|---|
| Polarité inversée détectée, TS invalide ou CHG_N périodique à environ 2 Hz sur plusieurs cycles | FAULT prioritaire, couper ARM_REQ et mémoriser le défaut avant disparition du signal |
| CHG_N bas durable, charge autorisée, courant compatible | CHG, même sous 100 mA. En appoint confirmé, éteindre CHG et faire pulser I-REAL |
| Détection batterie, impulsions de 250 ms, pause thermique possible | Filtrer les impulsions isolées. Si pause et fin sont indiscernables, laisser FULL éteint |
| CV observée puis CHG_N relâché, courant devenu nul dans l’incertitude, présence confirmée, USB et autorisations maintenus | FULL jusqu’à reprise, défaut, retrait, OFF ou perte USB |

## Vérifications à transmettre

- **Schéma B.** Vérifier les fonctions alternatives et états de reset, la séquence CE avant armement, les marges CC, les injections sur PA4/PB10/PB14 et le découplage effectif. Reporter les points de test du §3, PH−, les deux prises Kelvin, PA4, PB1, VDDA, POL_OK et ARM_REQ. Ne pas relier PH− au plan GND. Contrôler les empreintes et la polarité sur les lots PH et MSS22D18. Refaire les conversions, les essais BOOT1, BKIN et ILIM, et la cartographie des codes. Préserver les retours Kelvin, conserver tous les repères E8 et vérifier les nouvelles empreintes de C1/8/9/15 avant reprise du routage.
- **Limite matérielle du §6.** Les PTC réagissent à l’échauffement. VBUS peut dépasser le budget avant coupure, le LDO commun peut limiter sous 750 mA et faire redémarrer le MCU, SYS peut cycler. Aucune garantie de limitation instantanée ou d’indépendance des rails. Vérifier en B la tenue courant-temps des chemins et les limites des sources. Si la tenue ne peut être assurée, rouvrir A avant de figer le schéma.
- **Prototype avant cellule réelle.** Sur émulateur isolé et alimentation limitée, appliquer les essais du §6, dont inversion dans les deux ordres, respect des limites BAT, courts-circuits maintenus et retour USB avec MCU bloqué. Vérifier TS et BYPASS, calibration en OFF, affichage à faible tension, tactile avec LED actives et déclassement thermique avant de publier les calibres.

## Achats et revue

**45 lignes, 142 pièces montées par carte et une sonde externe en sus.** Même effectif que E8, 55 résistances 0603 et 16 MLCC. Les kits couvrent 49 résistances et 16 condensateurs par carte sous réserve de qualification. Au maximum 18 pièces par valeur pour trois montages, sur 20 résistances ou 25 condensateurs par valeur.

| 0603 ±1 % hors kit | Deux cartes | Trois cartes | Motif |
|---|---:|---:|---|
| R8 3,48 kΩ | 2 | 3 | 3 kΩ donnerait 1,544 A au pire sur IN, 4,7 kΩ limiterait à 1,335 A |
| R20 8,66 kΩ | 2 | 3 | 10 kΩ dépasse 8,9 kΩ et 7,5 kΩ porterait le démarrage à 119 mA typiques |
| R23 2,43 kΩ | 2 | 3 | 3 kΩ rapproche les codes 3 et 4 et abaisse le maximum à 1,413 A |
| R24 1,21 kΩ | 2 | 3 | 1 kΩ ferait passer la résistance minimale sous 590 Ω |
| R32/R34 120 kΩ | 4 | 6 | Marge PA4 en inversion et fuite OPA2 |

Au tarif indicatif B11 de 0,01–0,05 CHF par pièce, 0,12–0,60 CHF pour deux ou 0,18–0,90 CHF pour trois, hors lots et port. R9 (20 mΩ, 1 W, 2512), les CTN et les PTC restent hors kits, stock non confirmé. Aucun achat engagé. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). MSS22D18 estimé à 0,10 CHF pièce sur la base du [lot de 20 indexé](https://no.pricearchive.org/aliexpress.com/item/1005005751473683). Aucune offre garantie, notamment PMOS et PTC. Hypothèses par famille pour les nouvelles lignes (0,10–0,60 CHF par PTC, 0,03–0,20 par PMOS).
