# Li-CHARGER 1S — Architecture proposée

**Phase A en cours · 18 décembre 2026.** Deux circuits principaux (BQ et CH32), trois auxiliaires (LDO, pilote LED, comparateur) et une protection ESD à diodes. Architecture simplifiée, sans validation matérielle. Voir les points ouverts en fin de rapport.

[Spécification](../SPEC.md) · [BOM provisoire](../BOM.csv) · [Broches du MCU](MCU.csv) · [Décisions](../ADR.md)

## Choix principaux

| Fonction | Proposition et limite |
|---|---|
| Charge | [BQ24074RGTR](../sources/bq24074.pdf) 1S à 4,2 V avec Power Path. Cinq pièces BZF commandées, lot à contrôler. Fig. 10-12, ITERM et TMR ouverts pour 10 % et 30 min / 5 h typiques. |
| Commande | [CH32V203C8T6](https://datasheet.lcsc.com/datasheet/pdf/f35dfe12b06bb4ec437509801418cffd.pdf) avec cinq [entrées tactiles WCH](https://github.com/openwch/ch32v20x/blob/b375bbbc7dfe8642d6fb7c17e6d3207ee1c3c9c1/EVT/EXAM/TOUCHKEY/TKEY/User/main.c) et programmation UART. Prix de départ relevés chez LCSC de [0,46 USD](https://www.lcsc.com/product-image/C3001172.html) contre [3,75 USD](https://www.lcsc.com/product-image/C46046.html) pour le STM32F072RBT6. PA0 à PA3 et PA5 pour le curseur, PA4 pour OPA2 et ADC4. Vérifier sensibilité et démarrage UART. |
| Mesure | Courant net par OPA1 du CH32 et shunt Kelvin 20 mΩ. Tension différentielle PH+ − PH− par OPA2 et ADC4. Objectifs après calibration ±20 mV et ±30 mA, hystérésis 10 mV et 10 mA. |
| Affichage | [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf) fig. 1 à 36 canaux, adresse I²C 0x3C avec AD à GND. PB6/PB7 avec 4,7 kΩ vers VLOG, PA15 vers SDB rappelé bas. Les 34 LED utilisent un seul pilote et deux voies restent libres. |
| Mécanique | Essayer 95 × 85 mm, deux couches, quatre M3, refusion dessus. Réserver 60 × 12 mm au curseur sur les deux faces, loin de la puissance. Pogo au pas de 1,27 mm dans l’ordre GND, VLOG en mesure, TX, RX, BOOT0, NRST. |

## Charge et commandes (§2, §4 et §6)

**Découplage BQ24074.** Placer deux 10 µF 0603 en parallèle de BAT à VSS et deux de OUT à VSS, près des broches ([TI, §7 et fig. 10-12](../sources/bq24074.pdf)). La [courbe TDK C1608X5R1A106K080AC](https://media.distrelec.com/Web/Downloads/_t/ds/C1608X5R1A106K080AC_eng_tds.pdf) donne environ 5,6 µF par paire à 4,5 V. Valeur typique. Confirmer en B les 4,7 à 47 µF effectifs par rail avec tolérance, température et polarisation. Pour cinq cartes, 20 pièces. Vérifier la référence du kit avant emploi.

**Trois MSS22D18 CMS, levier 2 mm.** Pour I-SET / I-REAL, commun du premier pôle vers PB3 avec rappel haut interne, I-REAL à GND et I-SET ouvert. Laisser le second pôle libre. Pour CHARGE et NTC, utiliser les deux pôles décrits ci-dessous. Avant de figer l’empreinte, vérifier le plan CMS, les communs et le sens réel. Essai de coupure avant fermeture prévu par l’utilisateur sur les deux pôles du lot, résultat en attente.

**CE actif bas.** Rappel de 10 kΩ à OUT. De CE vers GND, deux AO3400A en série (drains côté CE, grilles POL_OK et ARM_REQ), puis le contact ON du premier pôle CHARGE. OFF ouvre physiquement ce trajet. PC15 lit le contact côté source avec rappel à VLOG, niveau bas en ON. N’activer PA8 ARM_REQ que si USB, polarité, température, présence et réarmement sont validés. Le second pôle bloque le retour en OFF sous USB.

**Consigne en RAM.** Initialiser au code 0 (100 mA) au démarrage, sur perte USB et sur le front ON → OFF uniquement. Écrire en OFF et I-SET après retrait du doigt. Geler en ON. Sur perte USB, défaut ou absence détectée, retirer ARM_REQ avant toute écriture. Exiger OFF observé sous USB valide puis ON. Un redémarrage IWDG réinitialise le code. Contrôler le retour USB rapide pendant un blocage du MCU, le verrouillage dépend désormais du logiciel.

**ISET direct.** 8,66 kΩ permanents vers GND. PD0, PB4, PB12 et PB13 pilotent respectivement quatre AO3400A, sources à GND et drains reliés à ISET par 9,53 / 4,75 / 2,43 / 1,21 kΩ. Rappels bas. I = 890 / R parallèle en ampères. Avec 40 mΩ par voie, 16 codes croissants donnent 103 à 1 485 mA, arrondis aux 15 graduations. À ±1 %, bornes résistives 593–8 747 Ω dans les 590–8 900 Ω TI. Avant ILIM, 975 / 593 ≈ 1,64 A. Ne modifier les bits que CE inactif.

## Mesures et calibration

**I-REAL.** Adapter la mesure bidirectionnelle côté masse de [TI TIPD156, fig. 2](https://www.ti.com/lit/ug/tidu357a/tidu357a.pdf) avec OPA1 du [CH32V203, §2.5.22 et tableau 4-31](https://digi-electronics.oss-us-west-1.aliyuncs.com/pdf/33213/CH32V203K8T6-datasheet.pdf). Prendre les deux connexions de mesure directement sur le shunt. Le retour côté transistor est positif en charge. L’ADC seul ne verrait que 2 mV par graduation, soit 2,5 points à 3,3 V.

- PB11 (−) reçoit ce retour par 1 kΩ et la sortie PB1 par 30 kΩ. PB15 (+) reçoit VDDA par 62 kΩ et la masse Kelvin par 1 kΩ. PB1 sert de sortie OPA1 et d’entrée ADC9.
- V(PB1) ≈ 31 × VDDA / 63 − 0,60 × I en ampères. À 3,3 V, 1,34 mA par point. À 1,5 A, le shunt perd 30 mV et 45 mW. À VDDA 2,7 V, ±1 % et offset ±6 mV, sortie estimée de 0,20 à 2,50 V. Vérifier excursion et stabilité.

**Calibration UART.** Étalonner VREFINT avec VDDA mesuré. Suivre VDDA pour I-REAL, la tension et CC. Si la référence est invalide, bloquer charge et modes USB forts.

1. Sous USB, CHARGE OFF et PH vide, moyenner 1 000 lectures stabilisées du zéro.
2. Avec un émulateur de batterie limité en courant et isolé, mesurer un courant de charge proche de 1 A au multimètre. Moyenner 1 000 lectures au même régime. Utiliser le courant mesuré et calculer le gain signé par différence des deux points à VDDA stable.
3. Enregistrer zéro, gain, VDDA et référence en Flash, puis relire. I = gain × (code − zéro) à VDDA constant. Contrôler la dérive du zéro (offset initial équivalent à 300 mA), la compensation de VDDA et le signe en décharge.

**Tension batterie (§2).** Soustracteur [TI SBOA092B, schéma « Difference Amplifier », p. 74](https://www.ti.com/lit/an/sboa092b/sboa092b.pdf#page=74) avec [OPA2 du CH32V203, table 4-31 et brochage](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). Prendre les deux tensions au connecteur PH, avant les chutes du retour. Quatre résistances 0603 à ±1 %.

- PH+ → 30 kΩ → PB14 (OPA2_CH0P) → 10 kΩ → GND.
- PH− → 30 kΩ → PB10 (OPA2_CH0N). Contre-réaction de PA4 (OPA2_OUT1 et ADC4) vers PB10 par 10 kΩ. Laisser PA4 en mode analogique.
- PA4 ≈ (PH+ − PH−) / 3, soit 1 à 1,50 V pour 3 à 4,5 V. À VDDA 3,3 V, une graduation de 100 mV vaut environ 41 points ADC. Ne plus corriger par I-REAL ou la chute de la SS14. OPA1 reste dédié au courant.

**Étalonnage.** Suivre VDDA et ajuster pente et offset par carte à 3,2 et 4,2 V sur émulateur, au voltmètre entre PH+ et PH−. L’offset OPA de 6 mV peut représenter 24 mV côté batterie avant étalonnage. Le désaccord des rapports résistifs peut encore introduire environ 30 mV par volt de déplacement commun des bornes après étalonnage à PH− fixe. Vérifier la cible ±20 mV en OFF sous USB.

**Inversion.** OPA2 sature au lieu de mesurer une tension négative. Garder le TLV7011 pour POL_OK. Pour PH− à 8,46 V et PA4 forcée à 0 V, PB10 vaut environ 2,12 V et le courant vers PA4 environ 212 µA. Cette estimation ne vaut plus si PA4 est en haute impédance au reset ou hors alimentation. Vérifier les tensions et injections dans ces états avant validation.

## USB et alimentation (§3 et §5)

- **Entrée.** Port 5 V conforme vers BQ IN (1 µF) et branche VBUS externe. [TI fig. 9-2 et tableau 7-2](../sources/bq24074.pdf). EN1 à GND. EN2 bas au reset, BQ limité à 90–100 mA. LED et sorties coupées, logique estimée à 25 mA. PGOOD et CHG sur PC13 et PC14 avec rappels à VLOG.
- **CC.** [ST AN5225 fig. 3, tableaux 6–7](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf#page=9). [TPD2E2U06](https://www.ti.com/product/TPD2E2U06) au port, une voie par ligne CC vers GND. Par ligne, 5,36 kΩ vers GND en parallèle avec 43 kΩ en série vers ADC et 100 kΩ de l’ADC à GND. Rd effective 5,17 kΩ en service, ADC ×1,43 pour retrouver CC1 (PA6) et CC2 (PB0). Vérifier injection avant VLOG, lecture longue, fuites et seuils 0,66 / 1,23 V. Si doute, ne pas autoriser de courant élevé.
- **Annonce.** PD1 USB_REQ commande EN2 et la branche VBUS si PGOOD actif et une seule CC qualifiée 1,5 ou 3 A. PB9 USB_3A commande un AO3400A reliant 3,48 kΩ à GND en parallèle sur les 1,8 kΩ ILIM uniquement à 3 A. Sur annonce 3 A, la limite typique d’entrée du BQ est de 1,36 A avant consommation de la carte (1 610 A·Ω / 1,186 kΩ, TI §8.5). Avec 1 720 A·Ω et −1 %, maxima BQ de 966 et 1 465 mA. Ajouter 100 mA nominaux sur VBUS et 2 mA auxiliaires. Les sorties SYS et 3V3 sont déjà dans le budget BQ. Le PTC ne garantit pas cette enveloppe en défaut.
- **Séquence.** Horloge interne et remappage PD0/PD1. Lire CC toutes les 5 ms, hausse après 100 ms stables, repli immédiat en cas de baisse. Armer l’IWDG avant toute activation, 720 cycles LSI visés (12 à 28,8 ms), rafraîchir après contrôle complet ou repli. Vérifier le délai total [tSinkAdj de 60 ms](https://core-electronics.com.au/attachments/localcontent/USBType-CSpecR2_109804815f5.pdf#page=237), les GPIO en ROM et les états hors tension.
- **Rappels.** Quatre réseaux isolés CAY16 de 10 kΩ. Vers GND pour les quatre ISET, USB_3A, USB_REQ, LOAD_EN, ARM_REQ et BOOT1. Quatre rappels de CE, PGOOD, CHG et CHARGE_ON_N selon les rails indiqués. Les trois autres relient chaque grille PMOS à sa source.

### Sorties par MOSFET et PTC

[TI SLVA716A fig. 16](https://www.ti.com/lit/an/slva716a.pdf#page=10) adaptée avec rappel 10 kΩ. Chaque rail traverse un [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) source côté alimentation puis son PTC avant le connecteur. Pour VBUS seulement, deux PMOS tête-bêche à sources communes pour bloquer en OFF. Un AO3400A par branche tire les grilles vers GND. Commande par USB_REQ pour VBUS, PB8 LOAD_EN pour SYS et 3V3 après stabilisation, y compris sur batterie seule. Ne pas alimenter les sorties de l’extérieur.

| Sortie et PTC [Littelfuse 1206L](https://www.littelfuse.com/assetdocs/littelfuse-ptc-1206l-datasheet?assetguid=2b6a1515-d4ee-4c83-8bd4-152b4901b8f5) | Usage continu visé | Maintien à 40 °C | Déclenchement à 20 °C | Chute estimée à la charge visée |
|---|---:|---:|---:|---:|
| VBUS 5 V, 020YR | 100 mA | 170 mA | 420 mA | 0,28 V |
| VLOG 3,3 V, 035YR | 100 mA | 300 mA | 750 mA | 0,13 V |
| SYS variable, 050YR | 350 mA | 420 mA | 1 A | 0,28 V |

Calcul indicatif avec R1max après réarmement et 85 mΩ par PMOS à 25 °C. Aucun courant de pointe promis. Les PTC du stock ne présentent pas de courbe confirmée. Le temps de coupure dépend du courant et de la température. Un rail peut s’effondrer avant le déclenchement. Tester aussi le redémarrage sur court-circuit persistant.

**LDO commun.** [AP2112K-3.3TRG1, schéma type p. 2 et caractéristiques p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf), 20 en stock à identifier. Relier VIN et EN à OUT interne avant la protection SYS, 1 µF céramique effectif de chaque côté. VLOG alimente la carte et la branche 3V3. Viser OUT ≥3,5 V avant pertes de sortie. À 4,5 V et 159 mA, 0,19 W dissipés, environ +35 °C à 184 K/W.

**Autonomie indicative.** À 3,7 V, 34 LED à 1,01 mA (58,5 × 1,3 V / 75 kΩ), logique 15 mA, pilote 9 mA, LDO 0,08 mA et décharge BAT 3,7 mA donnent 62 mA. Sur 600 mAh utilisables, environ 9,7 h ou 16,5 h à 25 % de luminosité. Avec SYS et 3V3 au maximum et toutes les LED, environ 512 mA et 1,2 h. La capacité utilisable dépend du seuil d’arrêt et de la charge.

**Thermique.** Hypothèses de 40 °C ambiants, 80 K/W et 100 °C de jonction cible, soit 0,75 W. À BAT 3 V et OUT 4,3 V chargé à 60 mA, courant soutenable estimé à 354 mA sous 5 V et 271 mA sous 5,5 V. La graduation 1,5 A reste une consigne. Mesures thermiques nécessaires.

## Batterie protégée et changement en OFF

[PH direct](../images/PH-reference.png), 1 noir et 2 rouge proposés. Confirmer le [plan JST](https://www.jst.fr/core/file.get?path=doc%2Fjst%2Ffamily%2Fpdf%2Feph0125.pdf), l’écart d’empreinte de 0,20 mm et la polarité réelle.

- **Retour commuté.** [Maxim APP 4572 fig. 1](https://www.analog.com/en/resources/design-notes/reverse-battery-charger-protection.html) adapté au Power Path. PH+ rejoint BAT directement. Drain de l’[AO3400A](../sources/AO3400A.pdf) sur PH−. Relier la source et l’anode de la SS14 d’amorçage au même côté du shunt, puis l’autre côté à GND. Cathode de cette diode sur PH−. Aucun retour de puissance ne doit contourner le shunt. Le NMOS ajoute jusqu’à 72 mV à 1,5 A et 25 °C. Conserver la seconde [SS14](../sources/ss12.pdf) de GND vers PH+ pour limiter les excursions négatives de BAT. Sa tension directe dépend du courant et de la température. Elle ne garantit pas à elle seule la limite de −0,3 V.
- **Sans USB.** POL_OK doit amorcer le retour avant le MCU. Exemple à 3,4 V pack, budgets SS14 0,50 V, shunt 0,01 V et BQ 0,10 V, soit 2,79 V avant LDO. Après conduction du NMOS, environ 3,04 V avec 0,20 V de chute LDO. Démarrage non garanti à 3 V.
- **Sous-tension.** Activer le PVD interne du CH32 (PLS 101, descente typique 2,96 V, remontée 3,05 V). Au démarrage garder les autorisations basses tant que VLOG ne suffit pas. Sur alerte, désarmer CE, sorties et LED. Le reset interne peut attendre 1,9 V. Le PVD est une alerte logicielle, sans garantie de coupure instantanée. Même à 3,0 V pack, les pertes peuvent amener VLOG sous 2,7 V.
- **Polarité.** [TLV7011](../sources/tlv7011.pdf) sur VLOG. IN+ à PH+/2 par deux 100 kΩ. IN− reliée à PH−, PH+, GND et VLOG par 82 kΩ, 30 kΩ, 30,9 kΩ et 1 MΩ. À PH+ 4,23 V et VLOG 3,4 V, marge résistive ≥54 mV pour une cellule de 3 V, ≤−976 mV pour 4,23 V inversés, hors fuites. PH− peut atteindre 8,46 V. Décharger BAT par 1 kΩ. Vérifier BAT entre −0,3 et 5 V, y compris les fuites des SS14 à chaud. Chaîne autonome à 1,6 V, entrées rail à rail et sortie push-pull maintenue basse au démarrage. Le [LM393 classique](https://www.ti.com/lit/ds/symlink/lm393.pdf) à collecteur ouvert exige un rappel et sa plage de mode commun s’arrête vers VCC − 1,5 V à 25 °C. À 3,3 V, 1,8 V disponibles pour 2,1 V nécessaires sur IN+.
- **Grille.** POL_OK vers PB5 et via 4,7 kΩ vers la grille retour, rappel bas 100 kΩ. Un AO3400A tire cette grille à GND en OFF sous USB. Second pôle CHARGE vers sa grille avec rappel bas 100 kΩ, commun sur la grille, OFF relié à VBUS brut et contact ON non connecté. Le rappel de 100 kΩ décharge la grille en ON et évite un pont direct VBUS–GND même en cas de chevauchement. Vérifier le délai avant armement. POL_OK ne prouve pas la présence. Changer en OFF et attendre l’extinction hors USB.

## Sonde et signalisation

[BQ24074 §9.3.6](../sources/bq24074.pdf). Les deux communs du MSS22D18 NTC vont à TS et GND. Les deux paires de contacts sélectionnent la sonde ou le contournement, CTN 10 kΩ B3435 en ON, résistance 10 kΩ en BYPASS. Changer en OFF. Le BQ suspend la charge hors fenêtre, même si CHG reste bas. Les seuils internes seuls sont trop larges pour garantir 0–45 °C.

Pour FAULT et l’autorisation de CE, PA7 lit TS via 47 kΩ puis 39 kΩ à GND. Reconstituer TS par ×86/39. Autoriser entre 0,48 et 1,20 V uniquement sous polarisation valide. Avec 72–78 µA, pont et CTN ±1 %, modèle β et erreur ADC supposée ±35 mV sur PA7, les extrêmes calculés sont 4,8 à 42,2 °C. Confirmer la polarisation CE haut avant d’armer, sinon rester bloqué. Vérifier températures, sonde ouverte, court-circuit, commutation, contact soudé et BYPASS. Sans USB, aucune mesure TS garantie.

PGOOD et annonce valide commandent PWR fixe. Sur batterie seule, PWR clignote. FAULT prioritaire sur inversion, défaut CTN ou CHG à 2 Hz. Exclure les impulsions de détection de 250 ms (TI fig. 10-3/4). Qualifier CHG par le courant signé et l’historique. FULL exige CV observée, libération de CHG, courant ensuite nul et présence confirmée. Une pause thermique reste ambiguë. Dans le doute, éteindre FULL et les mesures incertaines.

## Points ouverts avant transmission à la phase B

- Contrôler OPA2 et ADC4 avec OPA1 et le tactile actifs. Vérifier sur émulateur la mesure différentielle en charge, décharge et OFF sous USB, ainsi que les entrées au reset, hors tension et en inversion.
- Qualifier la lecture TS avant CE et OPA1 et ADC4 avec les cinq électrodes. Confirmer les marges CC hors tension et sous alimentation.
- Vérifier les états des GPIO lors des baisses de tension et des échanges USB. Tester l’inversion et le réarmement sur émulateur avant toute cellule.
- Démontrer la protection des sorties sous chaque source. Le LDO peut limiter sous le seuil du PTC 3V3 et le BQ peut cycler sur défaut SYS. Mesurer les pointes VBUS avant échauffement du PTC. Ne pas considérer le §6 validé.

## Achats et revue

**47 références, 128 pièces dont 34 LED, 7,88 à 35,10 CHF par carte.** Estimation partielle des fourchettes de la BOM au 18 décembre 2026, sans déduction du stock, hors port, PCB et taxes. Repérages [BQ](https://www.aliexpress.com/item/1005013573307480.html), [MCU](https://www.aliexpress.com/item/1005013492851949.html) et [pilote](https://www.aliexpress.com/item/1005011743039355.html). MSS22D18 estimé à 0,10 CHF pièce sur la base du [lot de 20 indexé](https://no.pricearchive.org/aliexpress.com/item/1005005751473683). Aucune offre garantie, notamment PMOS et PTC. Hypothèses par famille pour les nouvelles lignes (0,10–0,60 CHF par PTC, 0,03–0,20 par PMOS). Résistances individuelles à ±1 %, réseaux de rappel à ±5 %.
