# Li-CHARGER 1S — Architecture pour le schéma

> **Mise à jour B11 du 20 décembre 2026.** Pour la révision de prototype validée sur `9ce5e6c`, voir [rapport B](B.md) et [brochage actualisé](MCU.csv). Les valeurs de découplage, J1, la commande TIM1, ISET2 et le réseau OPA2 ci-dessous décrivent la base A initiale.

**Phase A · revue du 18 décembre 2026.** Deux circuits principaux, trois auxiliaires et une protection ESD à diodes. Base validée en A. La substitution de résistances est validée avec B10 et C5 sur `cfc6bc1`. Aucun essai matériel effectué.

Lire [SPEC.md](../SPEC.md), la [BOM](../BOM.csv) et les [48 broches](MCU.csv) avec ce rapport. Les [ADR](../ADR.md) retracent aussi des versions abandonnées. Appliquer ADR-005, 025 à 027, 029, 030 et 032. Les courants de sortie sont des objectifs de prototype.

## Choix principaux

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](../sources/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec deux OPA, UART et cinq [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c). Repérage LCSC [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour STM32F072RBT6. |
| Mesure | Courant net par OPA1 du CH32 et shunt Kelvin 20 mΩ. Tension différentielle PH+ − PH− par OPA2 et ADC4. Objectifs après calibration ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. PB6/PB7 avec 4,7 kΩ vers VLOG, PA15 vers SDB rappelé bas. Les 34 LED dépassent les GPIO libres. Un seul pilote assure leur courant. |
| Mécanique | Essayer 95 × 85 mm, deux couches, quatre M3, refusion dessus. Réserver 60 × 12 mm au curseur sur les deux faces, loin de la puissance. Pogo au pas de 1,27 mm dans l’ordre GND, VLOG en mesure, TX, RX, BOOT0, NRST. |

## MCU, programmation et affichage (§2 à 4)

- [WCH §2.5.2 et §2.5.22](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). VLOG vers VBAT du MCU, VDD, VDD_IO et VDDA, VSSA/VSS à GND. Quatre 100 nF locaux dont VDDA. Horloge interne, remapper PD0/1, réserver PA13/14 au débogage. Alterner ADC et TKEY PA0/1/2/3/5, OPA maintenus. Interpoler le centre de pression selon §2.
- **Boot.** BOOT0 (44) vers GND par une 10 kΩ 0603 à ±1 % dédiée pour démarrer sur Flash. PB2/BOOT1 (20) vers GND par R56 de 4,99 kΩ ±1 %. Depuis B8, PB2 commande ISET2 après démarrage. Pour la ROM, USB présent et CHARGE OFF, lever BOOT0 à VLOG au reset. USART1 PA9 TX et PA10 RX croisés, 3,3 V, haute impédance hors tension. VLOG en mesure seule. Sous Debian, [wchisp en série](https://github.com/ch32-rs/wchisp/blob/main/README.md) pour identifier, écrire et vérifier. Relâcher BOOT0 puis reset.
- VLOG vers pilote et anodes, 1 µF + 100 nF locaux, REXT 75 kΩ vers GND. Avec la permutation demandée en [ADR-046](../ADR.md), utiliser [LED.csv](LED.csv) pour activer D4–18 par tension croissante et D19–33 par courant croissant. Les sorties OUT1–30 alternent entre les deux barres. OUT31–34 conservent PWR/CHG/FULL/FAULT et 35–36 restent libres. SDB rappelé à GND par 100 kΩ. Vérifier la luminosité à 1 mA, surtout bleu et vert, VCC minimum 2,7 V.

## Charge et commandes (§2, §4 et §6)

**BQ.** VSS et pad exposé à GND. BAT et OUT chacun vers GND par deux 10 µF 0603 parallèles. [TI, §7 et fig. 10-12](../sources/bq24074.pdf) exige 4,7–47 µF effectifs. [courbe TDK C1608X5R1A106K080AC](https://media.distrelec.com/Web/Downloads/_t/ds/C1608X5R1A106K080AC_eng_tds.pdf) donne environ 5,6 µF par paire à 4,5 V. Vérifier kit, tolérance et température en B.

**MSS22D18 CMS, levier 2 mm.** Trois DPDT. Affichage sur PB13 (SW3.5) avec rappel haut interne, I-REAL à GND, I-SET ouvert, premier pôle libre. Vérifier communs et coupure avant fermeture du lot.

**CE actif bas.** CE → deux AO3400A en série (drains côté CE, grilles POL_OK puis PA8 ARM_REQ) → CHARGE pôle 1 ON → GND. PC15 lit ce dernier nœud, bas en ON. OFF ouvre physiquement le trajet. Armer seulement si USB, polarité, présence, TS et réarmement valides.

**RAM.** Code 0 au reset, perte USB et front ON → OFF. Balayage neuf seulement en OFF + I-SET. Geler en ON. Retirer ARM_REQ avant repli. Après perte USB, exiger OFF observé sous USB valide puis ON. Réarmement logiciel à tester aussi sur retour USB rapide avec MCU bloqué.

**ISET.** 8,66 kΩ permanents vers GND. Branches parallèles 9,53 / 4,75 / 2,43 / 1,21 kΩ puis AO3400A vers GND, grilles PD0/PB4/PB2/PB3 du bit faible au fort. I ≈ 890/Réquiv en A. 16 codes de 103 à 1 485 mA, retenir le plus proche par graduation. ±1 % donne 593–8 747 Ω (TI 590–8 900 Ω). Pire cas 975/593 ≈ 1,64 A avant ILIM. Changer les bits CE haut.

## Mesures et calibration

**I-REAL.** [TI TIPD156, fig. 2](https://www.ti.com/lit/ug/tidu357a/tidu357a.pdf) adapté à OPA1 du [CH32V203, §2.5.22 et tableau 4-31](https://digi-electronics.oss-us-west-1.aliyuncs.com/pdf/33213/CH32V203K8T6-datasheet.pdf). Shunt Kelvin positif côté NMOS en charge.

- PB11 (−) reçoit ce retour par 1 kΩ et la sortie PB1 par 30 kΩ. PB15 (+) reçoit VDDA par 62 kΩ et la masse Kelvin par 1 kΩ. PB1 sert de sortie OPA1 et d’entrée ADC9.
- V(PB1) ≈ 31 × VDDA / 63 − 0,60 × I en ampères. À 3,3 V, 1,34 mA par point. À 1,5 A, le shunt perd 30 mV et 45 mW. À VDDA 2,7 V, ±1 % et offset ±6 mV, sortie estimée de 0,20 à 2,50 V. Vérifier excursion et stabilité.

**Calibration UART par carte.** Étalonner VREFINT contre VDDA mesurée. Si invalide, interdire la charge et le courant USB élevé.

Moyenner 1 000 lectures par point à VDDA stable, zéro sous USB en OFF sans batterie, puis environ 1 A mesuré au multimètre sur émulateur isolé. Enregistrer zéro, gain signé et VDDA en Flash. Corriger la variation de VDDA et vérifier en décharge. Offset initial équivalent à 300 mA au pire.

**Tension.** [TI SBOA092B, schéma « Difference Amplifier », p. 74](https://www.ti.com/lit/an/sboa092b/sboa092b.pdf#page=74) via [OPA2 du CH32V203, table 4-31 et brochage](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). Prises au PH, résistances 1 %.

- PH+ → 30 kΩ → PB14 (OPA2_CH0P) → 10 kΩ → GND.
- PH− → 30 kΩ → PB10 (OPA2_CH0N). Contre-réaction de PA4 (OPA2_OUT1 et ADC4) vers PB10 par 10 kΩ. Laisser PA4 en mode analogique.
- PA4 ≈ (PH+ − PH−)/3, soit 1–1,50 V et 41 points par 100 mV à VDDA 3,3 V. Aucune correction du retour.

Calibrer pente et offset à 3,2 et 4,2 V entre PH+ et PH−. Offset initial jusqu’à 24 mV ramené au pack. À ±1 %, erreur résiduelle possible de 30 mV/V de déplacement commun. Vérifier la cible en OFF sous USB.

En inversion, OPA2 sature. À PH− = 8,46 V et PA4 maintenue à zéro, PB10 ≈ 2,12 V et PA4 absorbe 212 µA. Calcul inapplicable en haute impédance. POL_OK seul décide de la polarité.

## USB et alimentation (§3 et §5)

- **USB4105-GF-A.** 5 V vers IN (1 µF) et branche VBUS. D+/D− et SBU libres. [TI fig. 9-2 et tableau 7-2](../sources/bq24074.pdf). EN1 à GND, EN2 bas au reset, 90–100 mA pour environ 25 mA de logique. LED et sorties coupées. PGOOD/CHG → PC13/14.
- [ST AN5225 fig. 3, tableaux 6–7](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf#page=9). [TPD2E2U06](https://www.ti.com/product/TPD2E2U06) au port sur CC1/2 vers GND. Chaque CC → 5,36 kΩ vers GND et 43 kΩ vers PA6/PB0 puis 100 kΩ à GND. Rd ≈ 5,17 kΩ. ADC ×1,43, seuils 0,66/1,23 V, marge minimale 40 mV. Acquisition longue, calibrer chaque voie. Hors VLOG, moins de 48 µA sous 2,04 V par 43 kΩ.
- **USB_REQ** (PB8) → EN2 et VBUS externe si PGOOD_N bas et une seule CC qualifiée 1,5 ou 3 A. ILIM 1,8 kΩ à GND, ajouter en parallèle 3,48 kΩ puis AO3400A à GND sur annonce 3 A seulement (PB9 USB_3A). Limites BQ 966/1 465 mA maximum (1 720 A·Ω, −1 %), typique haute 1,36 A avant charges. Ajouter 102 mA hors BQ dont 100 mA VBUS.
- **Repli.** Annonce ambiguë ou par défaut → USB_REQ, USB_3A et ARM_REQ bas. SYS et 3V3 externes seulement avec batterie utilisable ou USB qualifié. Lire toutes les 5 ms, monter après 100 ms stables, réduire immédiatement. Armer IWDG avant activation, 720 cycles LSI visés (12–28,8 ms), rafraîchir après contrôle. Vérifier [tSinkAdj de 60 ms](https://core-electronics.com.au/attachments/localcontent/USBType-CSpecR2_109804815f5.pdf#page=237).
- **Rappels 0603 ±1 %, quatorze de 10 kΩ et une de 4,99 kΩ.** R42–44 entre grille et source des PMOS. R45 supprimée, R56 de 4,99 kΩ sur ISET2/BOOT1. R46–49 vers GND pour USB_3A_SEL, USB_REQ, LOAD_EN et ARM_REQ. R50 vers SYS_RAW pour CE. R51–53 vers VLOG pour PGOOD_N, CHG_N et CHARGE_ON_N. R54–57 vers GND pour ISET0–3. Voir la [correspondance](C.pdf#page=11) et ADR-048.

### Sorties par MOSFET et PTC

[TI SLVA716A fig. 16](https://www.ti.com/lit/an/slva716a.pdf#page=10). Chaque rail → [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) source côté rail → PTC → barrette CMS 1×2 (1 positif, 2 GND). VBUS utilise deux PMOS tête-bêche à sources communes. Par branche, un AO3400A tire les grilles à GND sur USB_REQ pour VBUS ou PD1 LOAD_EN pour SYS et 3V3 après stabilisation. Aucune alimentation externe des sorties.

| Sortie et PTC [Littelfuse 1206L](https://www.littelfuse.com/assetdocs/littelfuse-ptc-1206l-datasheet?assetguid=2b6a1515-d4ee-4c83-8bd4-152b4901b8f5) | Usage continu visé | Maintien à 40 °C | Déclenchement à 20 °C | Chute estimée à la charge visée |
|---|---:|---:|---:|---:|
| VBUS 5 V, 020YR | 100 mA | 170 mA | 420 mA | 0,28 V |
| VLOG 3,3 V, 035YR | 100 mA | 300 mA | 750 mA | 0,13 V |
| SYS variable, 050YR | 350 mA | 420 mA | 1 A | 0,28 V |

Chutes avec R1max et 85 mΩ par PMOS à 25 °C. SYS interne 4,3–4,5 V sous USB régulé, sinon tension cellule moins retour et BQ (jusqu’à 100 mV à 1 A pour BAT >3 V). Aucune pointe garantie.

**LDO.** [AP2112K-3.3TRG1, schéma type p. 2 et caractéristiques p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf) crée le 3,3 V absent du BQ. VIN et EN sur OUT avant protection SYS, 1 µF effectif de chaque côté. VLOG alimente carte et branche 3V3. Viser OUT ≥3,5 V. À 4,5 V et 159 mA, 0,19 W soit +35 °C à 184 K/W.

**Autonomie à 3,7 V.** 34 LED × 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA, LDO 0,08 mA et BAT 3,7 mA ≈ 62 mA. Pour 600 mAh utiles, 9,7 h à pleine luminosité, 16,5 h à 25 %, 1,2 h à pleine luminosité avec SYS et 3V3 chargés (512 mA).

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 60 mA, courant soutenable estimé à 354 mA sous 5 V et 271 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html). PH+ sur BAT. PH− au drain [AO3400A](../sources/AO3400A.pdf), source → shunt → GND. Chute NMOS ≤72 mV à 1,5 A et 25 °C. [SS14](../sources/ss12.pdf) d’amorçage anode à la source, cathode PH−. Seconde SS14 anode GND, cathode PH+, sans garantie à elle seule de tenir BAT ≥−0,3 V.
- Sans USB, à 3,4 V pack, amorçage estimé à 2,79 V avant LDO (SS14 0,50 V, shunt 10 mV, BQ 0,10 V). Démarrage à 3 V non garanti.
- CH32 PVD 101, descente typique 2,96 V, remontée 3,05 V. Sous alerte, désarmer charge, sorties et LED. Le reset peut attendre 1,9 V. La protection du pack ne garantit pas 3 V sur VLOG.
- [TLV7011](../sources/tlv7011.pdf) sur VLOG avec 100 nF, autonome avant le MCU dès 1,6 V. IN+ à PH+/2 (deux 100 kΩ). IN− vers PH−/PH+/GND/VLOG par 82/30/30,9/1 000 kΩ respectivement. À PH+ 4,23 V et VLOG 3,4 V, marge ≥54 mV pour cellule 3 V, ≤−976 mV en inversion 4,23 V hors fuites. BAT → 1 kΩ → GND.
- POL_OK → PB5 et 4,7 kΩ vers grille retour, rappel bas 100 kΩ. Un AO3400A la tire à GND en OFF sous USB. Source à GND, drain sur la grille retour. Grille d’inhibition rappelée bas par 100 kΩ, commun du pôle 2 CHARGE, OFF à VBUS brut, ON libre. Changer en OFF, attendre extinction hors USB.

## Sonde et signalisation

[BQ24074 §9.3.6](../sources/bq24074.pdf). Commun des deux pôles NTC sur TS et GND respectivement. Paire ON vers la quatrième barrette avec CTN 10 kΩ B3435, paire BYPASS vers 10 kΩ. Sélection en OFF.

TS → 47 kΩ → PA7 → 39 kΩ → GND. TI §8.5 donne 72–78 µA pour VIN > UVLO et VIN > VBAT + VIN(DT), sans condition CE. Autoriser seulement si TS reconstituée (×86/39) entre 0,48 et 1,20 V avant et pendant charge. Plage estimée 4,8–42,2 °C avec ±1 % et ±35 mV ADC. BYPASS ≈0,67 V, sans surveillance. Le BQ garde ses propres seuils plus larges.

PWR fixe sous USB qualifié, clignotant sur batterie seule. Présence indicative par POL_OK et tension différentielle plausible stable, puis courant et historique. Doute en ON → désarmer jusqu’à OFF puis ON. Éteindre mesures et FULL, conserver I-SET en OFF.

| Observation | Décision |
|---|---|
| Polarité inversée détectée, TS invalide ou CHG_N périodique à environ 2 Hz sur plusieurs cycles | FAULT prioritaire, couper ARM_REQ et mémoriser le défaut avant disparition du signal |
| CHG_N bas durable, charge autorisée, courant compatible | CHG, même sous 100 mA. En appoint confirmé, éteindre CHG et faire pulser I-REAL |
| Détection batterie, impulsions de 250 ms, pause thermique possible | Filtrer les impulsions isolées. Si pause et fin sont indiscernables, laisser FULL éteint |
| CV observée puis CHG_N relâché, courant devenu nul dans l’incertitude, présence confirmée, USB et autorisations maintenus | FULL jusqu’à reprise, défaut, retrait, OFF ou perte USB |

## Vérifications à transmettre

- **Schéma B.** Vérifier les fonctions alternatives et états de reset, la séquence CE avant armement, les marges CC, les injections sur PA4/PB10/PB14 et le découplage effectif. Reporter les points de test du §3, PH−, les deux prises Kelvin, PA4, PB1, VDDA, POL_OK et ARM_REQ. Ne pas relier PH− au plan GND. Contrôler les empreintes et la polarité sur les lots PH et MSS22D18.
- **Limite matérielle du §6.** Les PTC réagissent à l’échauffement. VBUS peut dépasser le budget avant coupure, le LDO commun peut limiter sous 750 mA et faire redémarrer le MCU, SYS peut cycler. Aucune garantie de limitation instantanée ou d’indépendance des rails. Vérifier en B la tenue courant-temps des chemins et les limites des sources. Si la tenue ne peut être assurée, rouvrir A avant de figer le schéma.
- **Prototype avant cellule réelle.** Sur émulateur isolé et alimentation limitée, appliquer les essais du §6, dont inversion dans les deux ordres, respect des limites BAT, courts-circuits maintenus et retour USB avec MCU bloqué. Vérifier TS et BYPASS, calibration en OFF, affichage à faible tension, tactile avec LED actives et déclassement thermique avant de publier les calibres.

## Achats et revue

**B11, 49 lignes de BOM, 142 pièces à monter dont 34 LED et une sonde externe en sus.** Somme partielle recalculée le 20 décembre 2026 sur les estimations existantes, 7,73 à 34,05 CHF par carte hors J1 et condensateurs 2,2 µF non chiffrés, sans déduction du stock, hors port, PCB et taxes. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). MSS22D18 estimé à 0,10 CHF pièce sur la base du [lot de 20 indexé](https://no.pricearchive.org/aliexpress.com/item/1005005751473683). Aucune offre garantie, notamment PMOS et PTC. Hypothèses par famille pour les nouvelles lignes (0,10–0,60 CHF par PTC, 0,03–0,20 par PMOS). Pour cinq cartes, prévoir 80 résistances de 10 kΩ et 5 de 4,99 kΩ en 0603 ±1 %. Le [kit en stock](../../../STOCK.csv) indique 20 pièces par valeur. Les deux valeurs et les quantités restantes sont à vérifier.
