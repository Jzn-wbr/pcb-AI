# B11 — Schéma électrique du 20 décembre 2026

[Projet KiCad](../kicad/li-charger-1S.kicad_pro) · [Schéma éditable](../kicad/li-charger-1S.kicad_sch) · [PDF vectoriel](B.pdf) · [Image](../images/B.png) · [ERC](ERC.rpt) · [BOM](../BOM.csv)

**B9 — Révision ciblée validée le 19 décembre 2026 sur `a4ae8bf`.** B8 validé le 19 décembre 2026 sur `68f2c05`. Architecture [A](A.md) validée sur `9cac176`, [spécification](../SPEC.md) révisée sur `da2bb06`. L’[ADR-039](../ADR.md#adr-039--maintien-des-diviseurs-cc-et-ts-b7-accepté-le-19-décembre-2026) confirme les valeurs des résistances CC et TS. La validation de C4 inclut la nouvelle correspondance des LED de A et B. Ni fabrication ni essai sur cellule réelle autorisés à ce stade.

**Décisions de conception.** PC15 lit SW1A en entrée (ADR-040). Le montage U3/Q9/Q10 est conservé dans les deux ordres de branchement (ADR-041). Voir les [décisions](../ADR.md), la matrice et le plan de mesure. Ne modifier ni le schéma électrique ni la BOM sans accord.

**Suivi C1 à C3.** Le 19 décembre 2026, les 36 affectations mécaniques de C1 ont été acceptées et appliquées au schéma. Depuis C2 (`504a810`), la demande de points traversants remplace les seules empreintes de TP1 à TP24 (ADR-043). Les contrôles de B8 ci-dessous décrivent la révision historique. Les 128 réseaux et la BOM restent identiques. Les [contacts complémentaires de C3](C.pdf#page=8) sont propres au PCB. Ils permettent notamment de reprendre R9.2 et VSSA sans sonder U4.

## B11 — Modification ciblée validée avec A et C6 sur `9ce5e6c`

[Brochage à utiliser](MCU.csv) et [plan de montage](C.pdf#page=11). Sur le [CH32V203 LQFP48](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf#page=22), PB3 commande ISET3 via la grille de Q16. PB13 lit SW3.5 avec rappel haut interne. Garder TIM1_CH1N désactivé pour éviter une sortie en court-circuit sur SW3.6 à GND en I-REAL. En I-SET le commun rejoint 4 flottant. Laisser 1–3 libres. Vérifier ces deux positions sur le lot.

PB8 pilote USB_REQ (R47, Q2 et EN2), PD1 pilote LOAD_EN (R48, Q5 et Q7). Garder I²C sur PB6/7, PB12 en BKIN, PA8 en ARM_REQ et PC15 en lecture. Horloge interne, activer PD0PD1_RM dans AFIO_PCFR1 ([WCH §10.2.11.2](https://ch32-riscv-ug.github.io/CH32V20x/datasheet_en/CH32FV2x_V3xRM.PDF#page=135)). Précharger les sorties à zéro avant activation. Maintenir USB_REQ bas jusqu’à qualification CC et PGOOD, LOAD_EN bas jusqu’à stabilisation, ISET à 0000 au démarrage. Aucun firmware dans le projet. Adapter le logiciel avant essai.

R56 seule à ±1 % donne 4 940,1 à 5 039,9 Ω contre 4 950 à 5 050 Ω en B10. Écart nominal −0,2 %, courant de rappel à 3,3 V de 0,661 contre 0,660 mA. Contrôler sur émulateur limité les rampes, le reset, le passage en ROM et le remappage GPIO. Vérifier PB2 bas avant libération de NRST en programmation et l’absence de commande prématurée.

Les 128 ensembles de bornes exportés en XML correspondent à B10 après échanges U4.26/39 et 6/45, SW3.2/5 et 3/6, et retrait de R45. ERC et parité sans écart. Les essais physiques restent ouverts.

## B10 — Rappels individuels validés le 20 décembre 2026 sur `cfc6bc1`

À la demande de l’utilisateur, les quatre boîtiers de résistances indisponibles sont remplacés par 16 résistances 10 kΩ ±1 % 0603. La [BOM](../BOM.csv) comptait alors 18 pièces de cette valeur avec le BYPASS et BOOT0. Voir les feuilles [3](B.pdf#page=3), [4](B.pdf#page=4) et [6](B.pdf#page=6). Aucun changement de commande, de polarité ou de firmware.

Comparaison XML avec B9 sur les 128 réseaux. Pour chaque ancien boîtier numéro i et voie j de 1 à 4, les broches j et 9−j correspondent respectivement à 1 et 2 de R(41 + 4 × (i−1) + j). Les ensembles de connexions sont identiques après cette substitution. R45 et R56 donnaient ensemble 4,95 à 5,05 kΩ au lieu de 4,75 à 5,25 kΩ. KiCad 9.0.2, ERC vierge. Les validations antérieures restent historiques pour les éléments remplacés.

## B9 — Correspondance de l’affichage

[Feuille 8](B.pdf#page=8) · [Table de commande dans l’ordre physique](LED.csv) · [Comparaison des affectations](C.pdf#page=9)

Les réseaux de 26 cathodes changent de sortie de U5 par rapport à C3 `c884662`. Les symboles gardent leurs références, couleurs et graduations. Les quatre voyants restent sur OUT31–34, OUT35/36 libres et désactivées. REXT, SDB, adresse, anodes et budget de courant inchangés. Les autres feuilles changent uniquement de cartouche et de bandeau.

Pour une barre de k segments, activer les k premières lignes du groupe D4–18 ou D19–33 de la table. Pour OUTn, PWM à l’adresse n et commande à 0x25 + n. Charger les deux groupes et les états avant l’actualisation via 0x25 selon [Lumissil, tables 2, 4 et 5](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=8). La table concerne le futur firmware. Vérifier canal par canal puis en mode cumulatif sur émulateur.

Vérifications B9 sous KiCad 9.0.2, ERC vierge, 128 réseaux. Les 34 couples broche–cathode correspondent à la proposition de C3 et à la carte. Les 94 autres réseaux sont identiques à C3 par comparaison XML des broches. Relecture de la feuille 8 et des graduations. Les contrôles historiques de B8 restent datés de cette révision.

## Lecture et modifications

Neuf feuilles A3. Ouvrir le projet dans `kicad/`. Conserver les huit sous-feuilles dans [sheets/](../kicad/sheets/) et les deux tables au niveau du schéma principal. La [racine](../images/B.png) relie les blocs. Les fils internes matérialisent les chemins électriques. VLOG et GND sont communs. B8 conserve les interfaces de B7 `97072a5`. Correspondances pour la lecture des documents antérieurs et des noms constructeur, y compris la BOM inchangée.

| B4 | B5 à B8 | Fonction |
|---|---|---|
| OUT | SYS_RAW | Rail interne avant Q6 et F2 |
| CE | CHG_CE_N | Entrée active basse de U1 |
| KELVIN | ISENSE_P | Pad 1 de R9 |
| PH_N | BAT_NEG_CONN | Retour J5.1 |
| USB_3A | USB_3A_SEL | PB9, commande de Q1 |

VLOG reste le rail logique permanent de 3,3 V, distinct de 3V3_EXT. VSSA est sur GND, référence physique R9.2. [MCU.csv](MCU.csv) reprend ces affectations. Aucun firmware dans ce projet à renommer.

| Feuille | Fonction et accès |
|---|---|
| [2](B.pdf#page=2) | USB-C et LDO, TP1 masse, TP2 VBUS, TP7 VLOG |
| [3](B.pdf#page=3) | BQ24074, TP3 BAT, TP5 SYS_RAW, TP10 ILIM, TP11 TS, TP23/24 PGOOD et CHG |
| [4](B.pdf#page=4) | Commande, TP9 ISET, TP12 CHG_CE_N, TP16 ARM_REQ, TP17–20 bits de consigne |
| [5](B.pdf#page=5) | Polarité, TP4 BAT_NEG_CONN, TP6 shunt, TP15 POL_OK |
| [6](B.pdf#page=6) | Sorties, TP8 3V3 externe |
| [7](B.pdf#page=7) | U4A, touches, JTP1–6, TP21/22 SWDIO et SWCLK |
| [8](B.pdf#page=8) | Pilote et 34 LED |
| [9](B.pdf#page=9) | U4B et U4C, TP13 courant et TP14 tension |

En C, garder accessibles C11–14 dont C11 sur VDDA, les deux extrémités de R9 et les testpoints. Voir les [circuits de référence et justifications par bloc](A.md) et [ADR-033 à 041](../ADR.md). Les correspondances importantes pour le firmware sont V_ADC4 = PA4, I_ADC9 = PB1, V_P/V_N = PB14/PB10, I_P/I_N = PB15/PB11, MODE = PB13 et RESET_N = NRST. JTP1 à JTP6 suivent l’ordre GND, VLOG en mesure, TX, RX, BOOT0, reset.

Deux circuits principaux U1 et U4, trois auxiliaires U2, U3 et U5, aucun ajout de fonction. Résistances individuelles ±1 %. D1 protège les CC. 49 références, 142 pièces à monter et une sonde externe par carte. Compléter le total partiel de A après cotation des 0805 et de J1.

- C2–C7, trois 10 µF 0603 par rail. D’après la [courbe TDK](https://media.distrelec.com/Web/Downloads/_t/ds/C1608X5R1A106K080AC_eng_tds.pdf) exploitée en A, à 4,5 V deux pièces donnent environ 5,6 µF. Avec les facteurs indicatifs de tolérance et de température, 5,6 × 0,90 × 0,85 = 4,28 µF, sous les 4,7 µF de TI. Trois donnent environ 6,43 µF dans ce calcul et 37,95 µF au nominal majoré, sous 47 µF. Contrôler la capacité réelle et le vieillissement du lot.
- C1, C8, C9 et C15 passent en [2,2 µF 0805 X7R](https://product.tdk.com/en/search/capacitor/ceramic/mlcc/info?part_no=C2012X7R1C225K125AB). 1 µF nominal à −10 % est déjà sous 1 µF. Avec 2,2 µF, les mêmes facteurs laissent 1,68 µF avant polarisation. Vérifier une rétention ≥60 % au point de fonctionnement. Conserver les six 100 nF.

## B8 — matrice électrique et essais du prototype

**Plan de vérification.** Les calculs sont des bornes ou des hypothèses de revue. Aucun essai matériel ni simulation. Utiliser exclusivement un émulateur isolé à énergie limitée. Ne pas provoquer un dépassement de limite pour le mesurer.

| Domaines, signaux et scénario | Comportement attendu, chemin inverse et critère | État |
|---|---|---|
| Tout absent, puis CC seule | Attendre la décharge des rails. Sans batterie, [CC peut précéder VBUS](https://www.st.com/resource/en/application_note/an5225-usb-typec-and-power-delivery-technology-stmicroelectronics.pdf) (fig. 3). À vide, PA6 ou PB0 atteint 2,04 × 100 / 143 = 1,43 V nominal, 1,44 V au pire à ±1 %. À VDD nul, plafond absolu 0,30 V. Vérifier la réalimentation de VLOG dans les deux orientations. | Choix accepté (ADR-039). Contrôle sur prototype |
| VBUS seul → IN → SYS_RAW → VLOG | EN1 et EN2 à zéro au démarrage, 90–100 mA au total dans U1. USB_REQ pilote aussi J2. Vérifier la montée de TP5 puis TP7, l’absence de commande parasite et la marge de courant avant qualification CC. | Rampes à qualifier |
| U1 → PA7 pendant montée et chute de VLOG | Sonde ouverte notamment, TS à 2,20 V donne jusqu’à 1,01 V à vide sur PA7 à ±1 %. Contrôler la séquence par rapport à VDD et les chemins d’injection. | Choix accepté (ADR-039). Contrôle sur prototype |
| BAT seule → U1, D2 et Q9 → SYS_RAW | Le retour peut s’amorcer même grille basse. VLOG peut sortir de régulation. Couper les commandes sur baisse de tension. Contrôler l’absence de retour vers J1. | Essai avant cellule |
| BAT et VBUS, dans les deux ordres | U1 répartit charge et système, la batterie peut fournir l’appoint. Le chemin vers J2 échappe à ILIM. À 1,5 A annoncés, 966 + 102 = 1 068 mA estimés. À 3 A, 1 465 + 102 = 1 567 mA. Ces sommes excluent les défauts. | Vérifier transitoires et thermique |
| J5 → U3, démarrage en inversion | Pour BAT = 4,23 V et retour = 8,46 V à VLOG nul, IN+ ≈ 2,12 V et IN− ≈ 3,10 V. Ces valeurs respectent les 0 à 5,5 V admis pendant la montée de VLOG. POL_OK reste bas pendant le reset interne. En OFF sous USB, Q10 tire la grille de Q9 à la masse. | Montage accepté (ADR-041). Essai sur émulateur |
| J5 et R9 → U4B/C hors VLOG | PB10 et PB14 FT, PA4 et PB1 non FT. R36 limite PA4, voir ci-dessous. PB11 reçoit le shunt via R28 et renvoie vers PB1 via R29. À 1,5 A, décalage nominal ±30 mV. Vérifier aussi D2 en amorçage, PB15 et la référence VSSA. | Mesurer fuites et réalimentation |
| U1 ↔ U4, reset, programme absent ou figé | PGOOD_N et CHG_N à drain ouvert, rappels à VLOG. USB_REQ vers EN2, USB_3A_SEL vers Q1, ISET0–3 vers Q13–16, ARM_REQ vers Q12, LOAD_EN vers Q5/Q7. Vérifier les rappels, y compris avant remappage de PD0/1. Le gel du cœur conserve les niveaux déjà commandés. | Vérifier OFF et réarmement |
| SW1, SYS_RAW et VLOG | PC15 en entrée lit ON = 0 et OFF = 1 sous VLOG. En OFF, SW1A ouvre le retour de Q11/Q12 et R50 ramène CHG_CE_N à SYS_RAW. Vérifier TP12 haut en passant sur OFF avec le logiciel figé en charge. | Montage accepté (ADR-040). Essai sur émulateur |
| Perte et retour VBUS sur batterie | PGOOD_N haut vers PB12 doit désarmer TIM1. Une coupure non signalée peut laisser ARM_REQ actif. Vérifier aussi la sortie J2 pendant le délai logiciel. | Essai obligatoire, séquence ci-dessous |
| VLOG commun à U3/U4/U5 | Aucun décalage de rail nominal. Les seuils de fonctionnement diffèrent. R41 maintient SDB bas, SDA/SCL remontent via 4,7 kΩ. Vérifier que le bus reste inactif sous 2,7 V. SW3 exige un rappel interne sur PB13. | Vérifier brown-out et affichage |
| UART, BOOT0, NRST et SWD externes | Hors VLOG, adaptateur déconnecté ou sorties haute impédance, y compris RX cible, reset et horloge. JTP2 référence seule. Pas de protection déduite du mode FT. | Condition de mise en service |
| J2/J3/J4, retour externe, surcharge ou court-circuit | Ne jamais les alimenter. Q6 et Q8 peuvent réalimenter la carte. Voir analyse détaillée des trois PTC et des réessais. Maintenir SYS à 350 mA comme objectif selon ADR-037. | Tenue non démontrée avant usage |

**Critères électriques.** [WCH, tables 4-1, 4-2 et caractéristiques GPIO](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). À VIO = 3,3 V, seuils calculés bas/haut de 1,02/1,915 V pour les entrées standard et 1,03/1,63 V pour FT. U1 garantit PGOOD et CHG bas ≤ 0,4 V à 5 mA. Le rappel de 9,9 kΩ minimum demande moins de 0,35 mA à 3,3 V. Recontrôler aux rampes. Les maxima absolus d’injection ±5 mA par broche et ±25 mA cumulés ne dispensent pas de respecter la tension admissible. [TI §7.4, p. 15–16](../sources/tlv7011.pdf#page=15) distingue la tolérance des entrées de U3 pendant la montée de VLOG et la comparaison spécifiée à partir de 1,6 V d’alimentation, en mode commun jusqu’à VCC + 0,1 V. [U1 §8](../sources/bq24074.pdf) recommande IN 4,35–10,2 V, 1,5 A sur IN, 4,5 A sur OUT et BAT en décharge. Les maxima absolus de courant correspondants sont 1,6 et 5 A. L’entrée du projet reste USB 5 V.

## Transmission au placement et au routage

Le champ KiCad **Implantation** de 25 repères est exporté dans la netlist XML. Il transmet une intention, sans imposer de géométrie au routeur. Aucune séparation artificielle de GND ni modification du profil. Contrôler en C la vue des pads et les voisinages, puis en D suivre les segments et les zones remplies de chaque départ jusqu’à sa destination.

| Bloc | Critère de contrôle C et D |
|---|---|
| J1, D1, U1 | Bord et pions selon plan HRO. Suivre A5/B5 jusqu’à D1 avant les branches de mesure. Retour court D1.3 au plan. C1 à IN13, C2–4 à BAT2/3, C5–7 à OUT10/11. Minimiser les deux boucles par VSS8. Contrôler cuivre et vias thermiques EP17, passage 1,5 A et appoint batterie. |
| R9 et J5 | R9.1 → R28.1 et R9.2 → R31.2 avec référence U4.8. Départ de mesure sur chaque pastille, distinct du départ de puissance. Aucun tronçon commun transportant la charge. Ne pas couper le plan sous le MCU. Vérifier la chute R9.2–VSSA sous charge. Prises J5.1 → R32.1 et J5.2 → R34.1, loin des PWM. |
| U2, U3, U4 | C8/9 vers U2.1/5, retour U2.2. C10 vers U3.5/2. C11 vers VDDA9/VSSA8, C12 vers 24/23, C13 vers 36/35, C14 vers 48/47. Contrôler la boucle complète de chaque paire et la liaison VLOG de VBAT1. |
| U5, tactile et mécanique | C16 puis C15 à U5.38, cuivre GND local 17/39/45. Aucun retour LED dans les prises analogiques. Inspecter les deux faces sous E1–5 et écarter PWM, I²C et puissance. Vérifier accès J1–6, sens SW1–3, alignement des LED, course des commandes et dégagement des sondes après assemblage. |

## Mesures critiques et couverture de SPEC §3 et §6

Valeurs nominales hors indications contraires. Accès physique à confirmer en C. Les tests de courant et de température nécessitent aussi une charge électronique, une mesure externe de courant et des sondes thermiques. Ne pas relier la masse de l’instrument à TP4 ou TP6.

| Point et signal | Référence | Condition | Attendu |
|---|---|---|---|
| TP2 VBUS, TP5 SYS_RAW, TP7 VLOG | TP1 | USB valide, régulation établie | 5 V nominal, 4,3–4,5 V, 3,3 V nominal |
| R3.1, R6.1, R27.1 | VSSA et VDD simultanés | VLOG absent puis rampes | PA6, PB0, PA7 entre −0,3 V et VDD + 0,3 V, absolu |
| TP3 BAT | TP4 différentiel | Émulateur, polarité normale | Tension imposée au PH. En CV, contrôler aussi BAT vers TP1 à 4,16–4,23 V |
| TP6 ISENSE_P | R9.2 différentiel | 1 A en charge | +20 mV ±1 % pour R9 seul, signe inverse en décharge |
| TP13 ADC9, TP14 ADC4 | U4.8 | OPA actifs, courant nul, VDDA 3,3 V, PH 4,2 V | ≈ 1,624 V et 1,407 V avant calibration |
| TP11 TS | TP1 | BYPASS puis défauts NTC | ≈ 0,67 V puis suspension pour sonde ouverte ou en court-circuit en mode NTC |
| TP15 et grille Q9.1 | TP1 pour TP15, Q9.2 pour la grille | Inversion sur émulateur isolé, USB en premier puis en second, montée et chute de VLOG | Vérifier que Q9 reste bloqué, sans impulsion de courant inverse. Relever POL_OK et VGS simultanément. |
| TP12 CHG_CE_N, TP15 POL_OK, TP16 ARM_REQ | TP1 | OFF, SYS_RAW valide, reset | CE ≥ 1,4 V, polarité selon U3, ARM bas. En autorisation CE ≤ 0,4 V |
| TP9 ISET, TP10 ILIM, TP17–20 | TP1 | Reset puis codes en OFF | 0000 initial. Vérifier hors tension les branches selon feuille 4 puis les courants sous source qualifiée |
| TP23 PGOOD_N, TP24 CHG_N | TP1 | USB valide puis retrait | PGOOD bas puis haut, CHG bas en charge. Distinguer impulsions et fin réelle |
| J2.1, J3.1, TP8 | GND local | Commandes actives | Respectivement VBUS, SYS_RAW, VLOG moins chutes sous charge. Voir [budget A](A.md) |
| JTP1–6, TP21/22 | JTP1 | SW1 OFF, cible autonome | Pas 1,27 mm, JTP2 mesure VLOG, TX cible, RX cible, BOOT0, NRST. SWDIO puis SWCLK |

## Démarrage, défauts et marges (§3 à §6)

**Mesures CC et TS.** PA6, PB0 et PA7 sont des entrées non FT selon le [brochage WCH LQFP48 et la table 4-1](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). Appliquer les limites de la table de test ci-dessus. [D1](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf), DCK 1/2 vers CC et 3 à GND, traite les décharges électrostatiques.

**Sonde TS.** [TI §8.5 et §9.3.6](../sources/bq24074.pdf) donne 72–78 µA, seuil chaud 0,27–0,33 V et froid 2,0–2,2 V. À sonde ouverte, 2,2 V / (86 kΩ × 0,99) ≈ 26 µA hors injection, insuffisants pour absorber 72 µA. En court-circuit TS tombe à zéro. Vérifier la suspension dans ces deux cas et le sélecteur en transition. BYPASS supprime la surveillance cellule. Contrôler les rampes sur émulateur, sans dépasser les limites des broches ni présumer un écrêtage interne.

**Sans programme.** À GPIO haute impédance, R46–49 maintiennent ARM_REQ, LOAD_EN, USB_REQ et USB_3A bas. Q12 ouvert, CE rappelé à OUT, EN1/EN2 bas, bits ISET rappelés à zéro et SDB bas. Confirmer ces niveaux depuis zéro volt, pendant reset et sous alimentation partielle. SW1 OFF ouvre CE et commande Q10 uniquement sous VBUS. Hors USB, [U3 DBV](../sources/tlv7011.pdf) compare IN+ 3 à IN− 4 et peut activer Q9 indépendamment du MCU. R14 rappelle sa grille au repos. Les diodes de Q11 et Q12 sont orientées du retour vers CE. Vérifier OFF avec PC15 en entrée et tester Q12 en défaut. Un court-circuit de Q9 supprime la coupure de polarité. Le verrouillage TIM1 exige son initialisation et ne couvre pas la panne du comparateur.

**Courants inverses et surtension.** [AO3400A](../sources/AO3400A.pdf) et [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf), SOT-23 G/S/D = 1/2/3. D2 et la diode de Q9 conduisent de KELVIN vers PH_N, donc une décharge peut amorcer le circuit Q9 ouvert. Q3/Q4 opposent leurs diodes à l’arrêt et conduisent dans les deux sens en marche. Q6 et Q8 seuls laissent un retour depuis J3/J4 vers OUT/VLOG par leur diode. Ne pas alimenter les sorties. Les PTC ne bloquent pas le sens inverse. Le seuil OVP de U1 vaut 10,2–10,8 V, bien au-dessus de 5,5 V. VBUS brut atteint aussi SW1, la branche J2 et la grille de Q10 en OFF (limite ±12 V). Ne pas étendre à la carte la tenue de U1.

**Thermique et découplage.** Sous 5,5 V, BAT 3 V, OUT 4,3 V à 60 mA, une consigne de 1,5 A demanderait environ 3,82 W à U1 avant limitation. Avec le budget de 0,75 W de [A](A.md), il reste (0,75 − 1,2 × 0,060) / 2,5 ≈ 271 mA. U2 à 4,5 V et 159 mA dissipe environ 0,19 W, soit +35 °C selon l’hypothèse de A. R9 à 1,5 A et +1 % dissipe 45,5 mW. C2–7 sont donnés pour 10 V sous 4,5 V maximum prévu. C1/8/9/15 et C10–14/16 sont prévus en 16 V sous 5,5 V au plus en régime normal. Placer chaque découplage au plus près avec retour court. Les courbes de polarisation, le lot des 100 nF, les LED, la CTN, les passifs génériques et les connecteurs restent à confirmer sur références et lots réels. Aucune qualification thermique ou matérielle acquise.

## Revue B8 et contrôles KiCad 9.0.2

- **Annotations B8.** Relecture des neuf vues et des détails de SW1, PC15 et U3 en gris. Contrôle géométrique SVG répété sur les neuf feuilles selon la méthode B6, sans conflit détecté dans le périmètre décrit.
- **Compacité B6.** Rapprochement des composants de chaque fonction avant ajustement des cadres. Les neuf feuilles passent de A2 à A3. Pour U5, pas graphique des sorties ramené de 6,35 à 5,08 mm dans le symbole local. Brochage et empreinte inchangés. Les espaces réservés aux interfaces et aux prises de mesure ont été contrôlés séparément.
- **Longueur des fils dessinés.** En additionnant |Δx| + |Δy| de chaque segment KiCad `wire` sur les neuf feuilles, on passe de 19 927,57 à 11 584,94 mm, soit −41,9 %. Réductions par feuille de 1 à 9 en pourcentage, 29,6 / 48,1 / 41,3 / 29,3 / 32,9 / 43,7 / 59,9 / 42,6 / 51,6. Ces longueurs concernent le dessin du schéma uniquement. Le routage du PCB reste à faire.
- **Dessin B6.** Inspection des neuf vues couleur et des zones denses en gris. Vérification géométrique temporaire sur SVG KiCad, en mm, par enveloppes des glyphes tracés contre fils orthogonaux, textes et cadres. Seuil 0,635 mm, hors éléments intrinsèques des symboles et labels de réseau attachés aux fils de la racine. Après correction, aucun conflit détecté dans ce périmètre. Dégagements estimés vers le fil le plus proche de 6,27 mm pour JTP5 et 2,08 mm pour JTP6. Limites du contrôle automatique, formes courbes des symboles, connexions internes et rendu imprimé. Relecture visuelle complémentaire des prises, MOSFET, contacts et sorties U5.
- **Quatre lectures.** Choix de conception arrêtés. Essais matériels selon la matrice. PCB à contrôler selon les départs physiques ci-dessus. Firmware à vérifier sur cible, particulièrement PC15, TIM1, seuils et I²C. Laboratoire limité à l’émulateur après résolution des limites électriques. Relecture des documents du projet et des exports, sans seconde qualification humaine de B8.


- ERC complet sans exclusion, zéro erreur et zéro avertissement. Les PWR_FLAG identifient VBUS et GND au connecteur. BAT 2/3 est bidirectionnel selon TI table 7-1. Le drapeau de source fixe de B3 y était inadapté et a été retiré. OUT 10/11 constitue une seule sortie de puissance avec un second contact passif dans le symbole. Les drapeaux ne qualifient ni la polarité ni le séquencement. Les broches inutilisées portent une croix ou le type NC (U2.4). PDF et PNG inspectés, notamment les branches ISET et les 34 cathodes.
- Export XML par `kicad-cli sch export netlist --format kicadxml`. B7 `97072a5` et B8 ont les mêmes 128 ensembles de connexions (repère, numéro), 476 broches dont 20 libres et les mêmes valeurs et empreintes des 166 repères hors alimentation. BOM, empreintes et profil du projet inchangés. Ce contrôle détecte une connexion accidentelle, pas une erreur commune au plan et à la table. Numéros de pastilles comparés aux broches pour les 161 symboles avec empreinte.
- [Bibliothèques locales](../kicad/libs/) via les tables [symboles](../kicad/sym-lib-table) et [empreintes](../kicad/fp-lib-table). Debian KiCad 9.0.2-1, 18 décembre 2026, [licence KiCad CC BY-SA 4.0 avec exception](https://www.kicad.org/libraries/license/). Symboles Device, Transistor_FET, power et 17 empreintes officielles recopiées sans liens 3D. Symboles fonctionnels redessinés le 19 décembre selon les fiches de A. Les MOSFET KiCad ont été agrandis pour distinguer les diodes et les broches. Les unités de U4 et SW1–3 partagent leurs boîtiers. Le modèle des GPIO décrit leur usage prévu. Les broches de U2 suivent le [SOT-25 Diodes](https://www.diodes.com/datasheet/download/AP2112.pdf), IN/GND/EN/NC/OUT dans l’ordre. Contrôler les modèles 3D en C.
- U5 créé selon [Lumissil, p. 16](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=16). Pas 0,40, largeur 0,25, longueur 1,00 sauf coins 0,80 mm. Rayon 0,125 mm généralisé aux extrémités des coins. EP 45 de 2,45 mm, quatre ouvertures de pâte de 0,95 mm, couverture 60 %. Relier 17 et 39 au pad par cuivre GND en C/D. La première ébauche à rayon générique donnait 0,1475 mm en coin. Après reprise du rayon constructeur et des longueurs, aucune violation sur U5.
- PCB temporaire à deux couches, une occurrence de chaque empreinte. Profil partiel issu des [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities), isolation CMS 0,15 mm et contrôle conservateur trou–cuivre 0,20 mm d’après NPTH–piste. SHA256 du projet d’essai inchangé avant/après DRC, `efdbdafc3cf9789a71f330ff983f4bcd401e3c09097ca0d1dd0607b09de4a853`. Aucun profil de production validé.
- Deux avertissements de sérigraphie des références SOT-23 et SOT-23-5, à déplacer en C. Sept liaisons non routées attendues sur ce coupon entre fixations PH et contacts USB. Aucune erreur de géométrie sur les 20 empreintes. E1–5 restent à dessiner sous masque en C. Vérifier la polarité de J5 et l’écart PH signalé en A.

Le 19 décembre 2026, après validation, 23 symboles et 20 empreintes ont été copiés à l’identique dans la [bibliothèque commune](../../../libraries/). KiCad 9.0.2 a exporté les 29 unités et les 20 empreintes en SVG. ERC sans violation et 128 réseaux inchangés. Le projet continue à utiliser ses copies locales.

## Références et décisions de B2 et B3 conservées

**SW1 à SW3.** [Plan utilisateur](../images/MSS22D18.avif), vue de dessus, H = 2 mm, corps 9,1 × 3,5 mm. Les six plages de [l’empreinte locale](../kicad/libs/footprints/Li.pretty/MSS22D18_CMS_H2_P2.5_R6.kicad_mod) mesurent 1 × (7,5 − 4,5)/2 = 1 × 1,5 mm. Pas 2,5 mm, rangées centrées à ±3 mm. Convention de numérotation de gauche à droite 1–2–3 puis 4–5–6, communs 2 et 5. A ferme 1–2 et 4–5, B ferme 2–3 et 5–6. Vérifier sur lot le sens du levier et la coupure avant fermeture. Ce plan prime sur la variante [FFTech](https://www.fftech-cn.com/product/mss-22d18-vertical-type-surface-mounting-dpdt-2-ways-smd-pcb-box-mount-micro-slide-switch.html) à plages de 2 mm. Écarter également C9900190765, traversant après import EasyEDA.

**J1, choix accepté pour B3.** Le [HRO TYPE-C-31-M-12](../sources/TYPE-C-31-M-12.pdf) remplace le USB4135 à six contacts de B2. Les 16 contacts et les quatre pattes de blindage permettent de réutiliser la référence sur des cartes USB 2.0. Pour ce chargeur (§3), A5 et B5 restent séparés vers CC1 et CC2 avec D1. Ils indiquent le courant annoncé par la source. A4, A9, B4 et B9 rejoignent VBUS. A1, A12, B1, B12 et les quatre S1 rejoignent GND. D+ (A6/B6), D− (A7/B7) et SBU (A8/B8) restent libres. Le calibre du connecteur ne change pas le budget USB. Comparaison XML de B2 et B3 effectuée, J1 seul change, les 466 broches déjà présentes conservent leur net.

**Implantation.** [Empreinte locale](../kicad/libs/footprints/Li.pretty/USB_C_HRO_TYPE-C-31-M-12_C165948.kicad_mod) dessinée selon « Recommend P.C.B Layout », p. 1 du [plan HRO du 08/12/2020](https://datasheet.lcsc.com/datasheet/pdf/9e56b777c022540fcce7c7f67825f55e.pdf), référence [LCSC C165948](https://www.lcsc.com/product-detail/usb-connectors_korean-hroparts-elec-type-c-31-m-12_C165948.html). Le plan prime sur l’empreinte KiCad 9.0.2, dont les trous de pion et les lumières avant diffèrent. Avant rotation, bord de carte à Y = +3,19 mm sur Dwgs.User, soit 5,79 mm des pions. Deux trous non métallisés Ø0,60 mm à entraxe 5,78 mm. Quatre lumières métallisées 0,60 × 1,70 et 0,60 × 1,40 mm à entraxes 8,65 et 4,18 mm. Jeu nominal trou–cuivre voisin de 0,20 mm, au seuil du profil partiel. Les pattes entrent d’environ 1 mm dans le PCB de 1,6 mm. Vérifier l’assise, le remplissage des lumières et la tenue mécanique. Tester les deux orientations de fiche.

**Achat.** [Lot AliExpress de 20](https://www.aliexpress.com/item/1005009843192571.html) retenu comme piste d’achat, [5,03 USD indexés](https://uk.pricearchive.org/aliexpress.com/item/1005009843192571) au 18 décembre 2026, environ 0,25 USD pièce hors port. Prix CHF, disponibilité et conformité du lot au plan HRO à confirmer avant fabrication. Aucune commande. SHA256 du PDF HRO archivé le 18 décembre 2026, licence non précisée, `6ae33d50ac47820114661138dc4e4659f40fdc5d4f485b46685dfec338da1a9e`.

**Perte USB, §2 et §4.** [WCH RM V2.5, table 1-1 et §14.3.7](https://ch32-riscv-ug.github.io/CH32V20x/datasheet_en/CH32FV2x_V3xRM.PDF#page=214) et [TI §9.3.5.7](../sources/bq24074.pdf). PGOOD_N reste lu sur PC13 et rejoint PB12/TIM1_BKIN. ISET2 passe à PB2/BOOT1, R56 seule donne 4,99 kΩ en B11. Flash si BOOT0 bas, quel que soit PB2. En programmation, CHARGE OFF, attendre PB2 bas avant de libérer NRST avec BOOT0 haut. Initialiser tous les bits ISET à zéro.

1. Conserver PA8 bas jusqu’à configuration et relecture de TIM1 sans remappage. PB12 entrée flottante avec rappel externe, BKE = BKP = 1, AOE = 0, OSSI = 1, OIS1 = 0, MOE = 0. PA8 en sortie alternative TIM1_CH1 active haut, canal forcé actif derrière MOE, CH1N désactivée. Aucun DMA sur MOE. Activer le watchdog.
2. Une perte signalée par PGOOD_N haut efface MOE de façon asynchrone, même si le cœur est bloqué. Le retour bas ne le réactive pas. Conserver le drapeau BIF jusqu’au traitement, invalider l’autorisation et remettre la consigne à 100 mA une seule fois. Effacer BIF seulement en OFF sous USB de nouveau valide. Refaire les contrôles, puis armer sur un nouveau ON. Vérifier BIF avant et après écriture de MOE et désarmer au moindre doute.
3. Tester au scope TP23, TP16 et TP12 avec cœur bloqué et temporisateur actif. Après une perte détectée, CE doit rester haut au retour avec SW1 sur ON. Inclure perte pendant l’armement et microcoupures. Une interruption non signalée par PGOOD ou trop brève pour BKIN reste à caractériser. Ce câblage ne programme pas le MCU à lui seul.

**Inversion.** R32–35 et R36, [WCH tables 4-1 et 4-31](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf). Avec PA4 flottante, PH_N traverse 120 puis 40,2 kΩ vers PA4, chargée par 4,7 kΩ. À ±1 %, 8,46 × 4,747 / (160,2 × 0,99 + 4,747) = 0,246 V contre 0,30 V admissible à VDD nul. À 9,5 V hypothétiques, 0,277 V. Hors fuites, PB10 reste sous 2,7 V dans ce dernier cas. En inversion avec sortie basse, moins de 60 µA à absorber. Charge résistive minimale de PA4 ≈ 4,17 kΩ, supérieure aux 4 kΩ requis. À 4,5 V différentiels et gain nominal, environ 321 µA dans R36, plus 10 µA de retour, sous 600 µA.

Avec 120 kΩ, une variation différentielle de fuite de 0,167 µA représente déjà 20 mV ramenés à la cellule. La précision après calibration, les fuites hors tension et les transitoires ne sont pas garantis par le calcul. Vérifier PA4 ≤ VDD + 0,3 V, absence de réalimentation et BAT ≥ −0,3 V dans les deux ordres sur émulateur. Recalibrer PA4 à 3,2 et 4,2 V en OFF et contrôler la dérive.

## Défauts des sorties (§5 et §6, ADR-027)

[TI BQ24074](../sources/bq24074.pdf), fig. 9-13, §8.1, 8.3, 8.5 et 9.3.4. [Littelfuse 1206L](https://datasheet.octopart.com/1206L050YR-Littelfuse-datasheet-130008768.pdf), tableau électrique p. 1 à 20 °C. Les trois PTC ont un temps maximal de 100 ms **à 8 A**. Ce délai ne s’applique pas à tout courant supérieur à Itrip. Une résistance froide minimale donne une enveloppe résistive à tension fixée, sans prédire le courant réel, les parasites ni l’évolution thermique.

| Sortie | Vérification avant déclenchement | Défaut maintenu |
|---|---|---|
| SYS | 050YR, 0,15 Ω min. À 4,2 V il faudrait au moins 0,84 Ω dans la boucle batterie pour borner passivement à 5 A. Exemple plausible à froid avec 0,10 Ω pack et connexions, 0,020 Ω shunt, 0,040 Ω NMOS, 0,050 Ω BAT–OUT et 0,060 Ω PMOS en plus du PTC, soit 4,2/0,42 = 10 A estimés. | Sur batterie ou en appoint, le BQ surveille BAT−OUT (200 à 300 mV en appoint), avec filtrage typique 250 µs et nouvel essai après 60 ms typiques. Les impulsions peuvent se répéter sans échauffer assez le PTC. Sous USB seul, ILIM limite le courant fourni par IN après le transitoire des capacités. |
| VBUS | 020YR, 0,65 Ω min. À 5,5 V, enveloppe 8,46 A avant impédance de source et paire PMOS. | Source limitée à 1,5 ou 3 A possible. Vérifier le délai à courant réel, la somme avec IN et la tenue des deux MOSFET. L’annonce CC ne borne pas physiquement la pointe. |
| 3V3 | 035YR, 0,30 Ω min. Décharge des capacités à 3,3 V, enveloppe résistive 11 A. [AP2112](https://www.diodes.com/datasheet/download/AP2112.pdf), caractéristiques 3,3 V, 50 mA typiques uniquement à VOUT nul. | Sous 750 mA, déclenchement du PTC non assuré. L’effondrement de VLOG peut faire tomber LOAD_EN, puis redémarrer le MCU en boucle. Vérifier le réarmement et la dissipation à tension intermédiaire. |

**Limite non levée.** Le BQ spécifie 4,5 A en fonctionnement et 5 A absolus continus sur BAT en décharge et OUT. TI ne donne pas ici de calibre impulsionnel autorisant le scénario SYS. La chute typique de 50 mV à 1 A ne garantit pas une résistance à 10 A. Le calcul indique un risque, il ne prouve ni la pointe exacte ni une destruction. Le shunt 1 W dissiperait 2 W à 10 A. La limite pulsée de 27 A du [AO3401A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3401A.pdf) ne garantit pas la tenue de toute la chaîne.

Le 18 décembre, l’utilisateur a demandé de garder SYS en l’état jusqu’aux essais (ADR-037). F2 reste le 1206L050YR avec 350 mA visés en continu. Si la tenue ne peut être démontrée, rouvrir A avant de retenir cette solution pour l’usage réel. Sur émulateur isolé uniquement, relever simultanément les courants BAT, OUT et sortie, tensions et températures pour court-circuit à l’activation puis en régime établi, jusqu’à stabilisation ou arrêt de sécurité. Répéter sous USB seul, batterie seule et appoint selon la sortie. Ne pas compter sur la coupure du pack.

**Critères de l’essai SYS.** Commencer à faible énergie avec limitation externe et charge électronique, journaliser simultanément BAT−OUT, VLOG, LOAD_EN et le courant de branche. Déclencher sur front de défaut, capturer la première pointe, sa largeur, les réessais et la décharge de C5–C7. Pour estimer l’énergie du shunt, intégrer 0,020 × I² sur la durée. Une impulsion hypothétique de 10 A pendant 250 µs représenterait 0,50 mJ dans le shunt et 1,25 mJ dans le BQ à 50 mΩ. Ni la forme d’onde ni la tenue ne sont garanties par cette estimation. Interrompre avant de sortir des limites documentées, notamment 4,5 A de fonctionnement du BQ, et ne jamais compter sur le protecteur du pack. Une mesure tronquée par la source ne qualifie pas le défaut réel. Si l’enveloppe impulsionnelle manque, demander une confirmation constructeur ou revoir le montage.

## Contrôles B réutilisables

- [TI](../sources/bq24074.pdf), fig. 10-12 et tables 7-1, 7-2. EN1 bas, EN2 bas au reset puis haut pour ILIM. À −1 %, 1,8 kΩ seul ou en parallèle avec 3,48 kΩ donne 0,966 ou 1,465 A maximum avec KILIM = 1 720 AΩ. ISET au code maximal donne environ 593 Ω au minimum, compatible avec 590 Ω. Le plafond en fonctionnement normal dépend donc d’ILIM. TMR ouvert donne 4 à 6 h en charge rapide, ITERM ouvert donne 10 % typiques en ILIM (9–11 % hors limitation thermique et DPPM), 3,3 % typiques en USB100.
- CE broche 4, rappel interne bas typique 285 kΩ. Avec rappel externe 10,1 kΩ vers OUT à 3 V, même en retranchant 10 µA supplémentaires, environ 2,80 V en OFF pour VIH ≥ 1,4 V.
- [CH32V203 V2.8](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf), brochage LQFP48 et tables 4-1, 4-2, 4-31. [MCU.csv](MCU.csv) cohérent pour OPA1 PB15+/PB11− → PB1 ADC9 et OPA2 PB14+/PB10− → PA4 ADC4. Relier VSSA au GND Kelvin. VDDA ≥ 2,4 V, pilote LED ≥ 2,7 V. À 3,3 V et ±1,5 A, PB1 nominal 0,724 à 2,524 V. PA4 nominal 1,005 à 1,508 V pour 3 à 4,5 V au PH. Garder la calibration par carte de A.
- [IS31FL3236A](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf), fig. 1 et table QFN44. OUT1/2 aux broches 43/44, OUT3–18 aux 1–16, OUT19–36 aux 18–35. GND 17, 39 et pad, SDB 36, AD 37, VCC 38, REXT 40, SDA 41, SCL 42. Garder OUT35/36 libres.
