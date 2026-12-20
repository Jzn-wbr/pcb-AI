# C5 — Placement du 20 décembre 2026

[Carte](../li-charger-1S.kicad_pcb) · [Assemblage et études, 11 pages](C.pdf) · [Dessus](../images/C-dessus.png) · [Dessous](../images/C-dessous.png) · [3D](../images/C-3D.png) · [SPEC](../SPEC.md) · [Transmission B](B.md#transmission-au-placement-et-au-routage) · [ADR-042 à 047](../ADR.md)

**A/B10 et C5 validés le 20 décembre 2026 sur `cfc6bc1`.** Base B9/C4 validée sur `a4ae8bf`. À la demande de l’utilisateur, remplacement des quatre réseaux de résistances par seize 0603 de 10 kΩ ±1 %. Les 128 réseaux électriques sont équivalents après substitution. [BOM](../BOM.csv) mise à jour. Les 14 contacts TG et TM restent propres au PCB. KiCad 9.0.2, ERC vierge, DRC avec toutes les erreurs de pistes, aucune violation géométrique ni différence de parité. **362 connexions ouvertes** comme en C4. Aucun routage, via ou plan rempli sur la carte livrée. Les repères User.1 et User.2 indiquent les réservations thermiques et les axes de puissance.

## Implantation des rappels

[Les 16 mesures avant et après](C.pdf#page=11) utilisent les centres des pastilles de signal. Les seize distances diminuent. R43 et R44 rejoignent les grilles de Q6 et Q8 à 2,1 mm au lieu de 8,9 et 18,7 mm. Pour les intercaler entre commande et puissance, Q5 et Q7 se décalent de 1,7 mm vers la droite, Q7 aussi de 1 mm vers le bas. La liaison Q5.3 → Q6.1 passe de 2,4 à 4,1 mm. La [copie d’essai](C.pdf#page=3) relie ces trois plages au recto sans via. Préserver le passage de 0,12 mm autour de Q4.2. Les autres composants conservés restent en place.

R45 se rapproche de PB2, R54–57 des grilles de consigne. R46–49 suivent leurs commandes. R50–52 se rapprochent de U1 et R53 de Q12. Préserver le passage des signaux entre le bloc de mesure et U5. Les 16 paires de bornes sont contrôlées au schéma. Les essais de pistes sont partiels.

## Puissance et retour (§2, §3, §5)

C1 `ca4d933` regroupait J1, U1 et J5 mais interposait les LED entre le shunt et le MCU. R9.1 → R28.1 mesurait 47,4 mm. C2 a séparé les ports pour ramener cette mesure à 5,3 mm et dégager le tactile. C3 garde cette organisation sur 98 × 96 mm. Un décalage de U1 de 10 mm vers l’USB ramènerait J1.A9 → IN de 27,6 à 17,7 mm en ligne droite mais allongerait BAT2 → J5.2 de 55,0 à 64,8 mm. Vers la batterie, ces valeurs deviendraient 37,5 et 45,3 mm et OUT11 → Q6.2 passerait de 22,4 à 29,6 mm. Ces variantes géométriques reportent les pertes d’un rail sur l’autre.

**Choix C3 maintenus en C5.** Rotation et déplacement de D3, dégagement par R13/14 et R19, décalage de Q1, R7/8 et Q3/4 pour élargir VBUS. [Essai local simultané](C.pdf#page=3) sur copie, 322 segments et 51 vias. Le tableau compare des chemins sur les deux copies, en comptant les sorties étroites des boîtiers. Cuivre nominal 35 µm à 20 °C, R ≈ 0,493 mΩ × somme des longueurs divisées par leurs largeurs. Un seul départ compté par rail pour comparer à géométrie équivalente, A9, BAT2 et OUT10. L’essai C3 relie aussi A4, BAT3 et OUT11.

| Trajet cuivre | Longueur C2 → C5, mm | Résistance C2 → C5, mΩ | Chute C2 → C5 à 1,5 A |
|---|---:|---:|---:|
| J1.A9 → C1 → IN13 | 36,5 → 36,3 | 22,2 → 14,4 | 33,3 → 21,7 mV |
| BAT2 → C2–4 → D3 → J5.2 | 62,3 → 61,1 | 26,4 → 17,9 | 39,6 → 26,8 mV |
| J5.1 → Q9.3 | 12,1 → 12,4 | 6,8 → 4,9 | 10,2 → 7,4 mV |
| Q9.2 → R9.1 | 2,85 → 2,85 | 1,64 → 1,64 | 2,45 → 2,45 mV |
| OUT10 → C5–7 → C8.1 | 39,1 → 46,3 | 22,3 → 19,8 | Courant partagé, voir ci-dessous |

- Bandes principales VBUS 0,90 → 1,96 mm, BAT 0,95 puis 1,50 → 1,68 puis 2,35 mm. Les quatre premiers trajets à 1,5 A donnent ensemble 85,5 → 58,3 mV et 128 → 87 mW. Comparaison à courant égal, hors U1, Q9, shunt, plan, vias, contacts et charge système. [Retour page 10](C.pdf#page=10) depuis les deux vias de R9.2 vers J1.S1 puis A12. Dans le polygone rempli, une bande de 2 mm sur 74,35 mm passe par (64, 54,3) et (12, 54,3) en mm depuis le coin supérieur gauche. À elle seule elle représenterait 18,3 mΩ et 27,5 mV à 1,5 A. Le plan répartira le courant. Contrôler la chute totale sous charge, y compris dans le sens batterie → SYS et en amorçage par D2.
- SYS traverse le verso sur 6,85 mm contre 18,87 mm. La bifurcation se rapproche de Q6.2. Sur le tronc à 1,38 puis 1,24 mm et la branche à 1,35 mm, 19,8 mΩ × (350 + 159) mA donne une enveloppe de 10,1 mV jusqu’à C8 hors vias. La branche LDO ne porte que sa part après séparation. Vérifier les sorties commutées VBUS → Q3/Q4 → F1 → J2, SYS → Q6 → F2 → J3 et U2 → Q8 → F3 → J4 sous 100, 350 et 100 mA avec les retours locaux. J2 contourne ILIM. Maintenir les restrictions sur l’appoint batterie, les retours inverses et les défauts de [B](B.md).

## Continuité thermique et découplages (§5 et §8)

[TI §12, fig. 12-1](../sources/bq24074.pdf#page=40) et [zoom page 4](C.pdf#page=4). Quatre vias Ø0,60/0,30 hors pâte. Depuis U1, x = −0,81 et +0,31, y = −2,36 et −3,24 mm vers le haut. EP17 rejoint VSS8 et EN1 à GND de part et d’autre de PGOOD. Les deux passages font 0,38 mm contre 0,28. Du bord de l’EP aux axes de la première rangée, projection de 1,52 contre 1,71 mm, soit environ 4 contre 6,1 carrés par branche. Les premiers axes sont à 2,38 et 2,50 mm du centre. Liaison de 0,53 mm sur 0,88 mm vers les suivants.

Les départs de R50 et R52 divisent la zone recto historique de 16 × 11 mm. Dans cet essai, le polygone directement relié aux quatre vias ne garde que 23,2 mm². La réservation User.1 est donc étendue vers le haut à 16 × 19 mm. Avec les liaisons de rappel, le remplissage atteint 205,0 mm² dont 177,4 mm² sur le polygone commun aux quatre vias, contre 75,8 mm² dans l’essai C4 plus petit. Protéger la jonction au nord des rappels en D, notamment au passage des LED. Au verso, 342,6 mm² sur 22 × 16 mm. Surfaces de polygones avant perçage, hors addition des pistes et plages. Préserver ce cuivre et inspecter la refusion. **Aucune validation thermique.** Les 3,82 W théoriques avant limitation dépassent largement le budget de 0,75 W de A, soit environ 271 mA à 5,5 V, cellule 3 V et SYS 60 mA. Mesurer sur émulateur.

- U2, 0,19 W estimé, broche 2 vers via à 0,98 mm par 0,38 mm. R9, 45,5 mW à 1,5 A, deux sorties GND de 0,60 et 0,90 mm vers vias à 1,34 et 2,25 mm. Q9 évacue par les plages et les bandes de 1,25 et 0,86 mm. U5.45 rejoint 17, 37 et 39, passage vers 17 puis via à 3,95 mm du centre par 0,24 puis 0,22 mm. Élargir par cuivre local dès que possible. Contrôler les températures du pilote, des MOSFET, des PTC et du shunt en charge simultanée.
- [Les 16 condensateurs page 7](C.pdf#page=7) conservent leurs distances. C1 aligné sur IN13 à 2,19 mm, C2–7 par rail et un via par retour. C8 revient à U2.2, C9 par plan. C10 à U3.5, vias locaux. C11–14 aux paires de U4, C16 avant C15 à U5.38 avec retour 39 et EP45. Vérifier VBAT1, inductances et retours LED sur le routage final.

## Mesures et routabilité (§2, §3 et §7)

| Critère | Contrôle C2 → C5 et marge |
|---|---|
| [Kelvin, page 5](C.pdf#page=5) | R9 vers R28 et R31 inchangés à 5,3 et 2,8 mm. Départs recto indépendants de Q9 et des vias de puissance. R9.2 → VSSA reste à 12,5 mm. 1 mV parasite représente 50 mA. |
| Batterie et réglages | J5 vers R32 et R34, 16,4 et 23,1 mm, groupés au verso. TP6, 9, 10 et 11 à 2,9, 1,8, 1,8 et 3,3 mm. TP2 passe de 7,5 à 10,8 mm de A4 pour tomber sur la bande VBUS. TP3 sur BAT. |
| [27 paires, page 8](C.pdf#page=8) | TG2 marqué G et TG3 rejoignent uniquement R9.2 et C11.2 au recto. Reproduire les exclusions de remplissage au verso, carrés de 1,46 mm centrés sur ces deux prises. Vérifier TG2–TG3 à pleine charge. Ne pas prendre le retour de puissance sur ces contacts. |
| Programmation et dynamique | TG5 près de IO et CLK. Pour le contrôle simultané de POL et VGS, utiliser TP15–TG4 et TM1–TM2 avec voies différentielles isolées. G9 et S9 à 1,94 et 3,76 mm des plages de Q9. S9, SH+ et BAT− ne sont pas des masses. |
| [Chevelu page 2](C.pdf#page=2) | Arbres couvrants minimaux euclidiens, croisements stricts entre réseaux. De C4 à C5, 3 281 → 3 196 mm et 547 → 476 croisements pour 362 segments. |
| [Deux couches page 6](C.pdf#page=6) | Copie avec zones remplies, 0 violation et 189 connexions ouvertes. Autre copie sans remplissage, 61 sorties supplémentaires à 0,12 mm et trois vias sous U4. 61 extrémités et 40 vias en attente, 233 connexions ouvertes, aucun conflit d’isolement. Jeu QFN de 0,15 mm. Routage global encore à démontrer. |

**[Permutation LED appliquée, page 9](C.pdf#page=9).** U5 conserve son orientation. Les quatre rotations en B8 donnaient 148, 198, 203 ou 141 croisements entre cathodes. La permutation demandée ramène les segments directs à 722,8 mm contre 762,8 et à 0 croisement mutuel contre 148. Les obstacles, anodes et sorties du QFN imposeront des détours. Aucun gain en vias garanti. Après synchronisation, comparer les 34 sorties à [LED.csv](LED.csv) et conserver les contacts TG et TM. Les essais locaux de puissance et de sortie des boîtiers ont été rejoués. Contrôle STEP refait sur C5.

- **Tactile.** [WCH p. 2](https://www.wch.cn/uploads/file/20181221/1545374322193831.pdf#page=2) et [SinOne p. 13](https://www.socmcu.com/upfile/SinOne%20TouchKey%20MCU%20Hardware%20Development%20Note%20V1.0.pdf#page=13). E1–5 sous masque, 59,2 × 10 mm, pas 11,6 mm et entrefer oblique ≈1,02 mm. Essai PA0–3/5 à 0,14 mm, au recto, sans croisement des touches. TKEY réserve le corps sur les deux faces, entrée par 0,5 mm en haut. Exclure les autres réseaux de cette bande et des départs, écarter la masse de plus de 1 mm dès que possible et retirer le remplissage d’essai au voisinage des entrées tactiles. Vérifier sensibilité, parasites, humidité, usure et ESD avant usage.
## Annexes de contrôle et de reprise

### Assemblage, accès et limites (§3, §6–10)

[Plan page 1](C.pdf#page=1), 196 repères, 80 références sérigraphiées et 38 prises identifiées. [Sondes selon la demande utilisateur](../libs/Li.pretty/Probe_PTH_090_030.kicad_mod), cuivre Ø0,90, perçage métallisé Ø0,30, anneau 0,30, masque ouvert des deux côtés, sans pâte ni cercle. Exclusion BOM contrôlée et 143 pièces au recto dans l’export de position. JLCPCB recommande au moins 0,5 mm pour réduire le risque de bouchage. Contrôler le centrage après HASL et ne pas compter sur un trou toujours libre. BAT− et SH+ ne sont pas GND. Les six pogo Ø1 au pas 1,27 mm gardent GND, VLOG en mesure, TX, RX, BOOT0 et NRST.

- USB à gauche, [plan HRO](../sources/TYPE-C-31-M-12.pdf), anneaux 0,20 mm. PH à droite, [plan JST p. 3](https://s3.amazonaws.com/snapeda/datasheet/S2B-PH-SM4-TB_JST.pdf#page=3), 2 rouge en haut et 1 noir en bas. Confirmer la [photo](../images/PH-reference.png), la polarité réelle au multimètre et l’écart de 0,20 mm de A. [Glissières](../images/MSS22D18.avif), gauche/droite SW1 OFF/ON, SW2 ON/BYPASS, SW3 I-SET/I-REAL. Contrôler course de 2 mm et coupure avant fermeture.
- Gabarits hypothétiques en projection sur l’assemblage STEP, câbles droits vers l’extérieur ou verticaux. Fiche USB de largeur 14 mm, PH de 9 mm, contreparties verticales de 6,6 × 6,6 mm, intervalle minimal 1,84 mm entre gabarits. Vérifier les surmoulages, rayons de courbure et corps de sonde réels. Quatre trous M3 Ø3,2, axes à 4 mm des bords, entraxes 90 × 88 mm. Rondelle ou outil Ø7 laisse 0,5 mm au bord et 3,06 mm aux composants. Maintenir le cuivre hors des appuis de vis et entretoises.
- Distance minimale axe de pointe vers corps de 1,25 mm à TG2, marge de 0,25 mm avec embout droit Ø2. Entraxe minimal de 2,25 mm entre TP6 et TM2, et de 2,59 mm parmi les paires prévues. Axe pogo à ≥4,98 mm des corps. Entre corps, 0,70 mm au plus serré entre Q9 et R9. Plages U1 à ≥0,625 mm des voisins, U4 à ≥0,70 et U5 à ≥1,20 mm. Prévoir brucelles et panne fines, accès vertical et refusion des QFN. Aucun composant au verso, vérifier les reliefs HASL et l’appui réel sur plaque.

### Fabrication et profil (§8–9)

[Capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) consultées le 19 décembre 2026. FR4 deux couches, 35 µm chacune, âme nominale 1,51 mm et masque vert 10 µm par face dans le modèle de 1,60 mm. Tolérance publiée ±10 %. Sérigraphie blanche. HASL sans plomb envisagé, planéité au QFN 0,4 mm à confirmer avant devis. Aucun prix vérifié.

Aucun fichier importable officiel identifié. [kicad-druid, commit 8af046d](https://github.com/Cimos/kicad-druid/blob/8af046d6a1839320a360a4b6790ac11eb27a78ae/JLCPCB/JLCPCB-2L-1oz.kicad_dru), [MIT](../rules/LICENSE), téléchargé le même jour. [Original](../rules/JLCPCB-2L-1oz.kicad_dru) et [copie active](../li-charger-1S.kicad_dru) identiques au commit. SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. Les six extensions KiCad de [.gitattributes](../../../.gitattributes) sont forcées en LF. Extraction Git avec `core.autocrlf=true` vérifiée sur le profil. [Projet](../li-charger-1S.kicad_pro) sauvegardé puis comparé au paramétrage attendu. Règle « JLCPCB: Trace Width » observée sur piste de 0,08 mm sur copie. Quatre erreurs « PTH Annular Ring » avec J1 B8, anneau mesuré par KiCad 0,1462 mm contre 0,18 minimum absolu et 0,25 recommandé.

- Piste et espacement 0,10 mm, CMS entre réseaux 0,15, bord fraisé et trou NPTH vers cuivre 0,20, PTH vers piste 0,28. J1 reste à la limite de 0,20 mm aux pions. Lumières métallisées ≥0,5 mm et longueur ≥2 largeurs. Masque 1:1, pont vert ≥0,10. Texte ≥1 mm, trait et jeu aux plages ≥0,15.
- Perçage via 0,15 mm et diamètre 0,25 minimum, NPTH ≥0,50. Privilégier 0,60/0,30 pour éviter les suppléments des petits perçages. Vérifier en D les intervalles de 0,25 mm entre pistes distinctes du même réseau, les ponts et les surcoûts. Le profil communautaire ne couvre pas tout et la règle d’espacement de même réseau est inactive dans l’original. Conserver la règle plus stricte de 0,254 mm entre trous du même réseau.

### Provenance et contrôle STEP

[Modèles locaux](../libs/3d/) du 19 décembre 2026. Quatorze modèles KiCad Debian 9.0.2-1 sous [CC BY-SA 4.0 avec exception](https://www.kicad.org/libraries/license/), noms des empreintes sauf U1, WQFN générique 3 × 3 à EP 1,60 au lieu de 1,68. Passifs, barrettes, LED et boîtiers génériques indicatifs. J1 [C165948](https://www.lcsc.com/product-detail/C165948.html) et U5 [C246443](https://www.lcsc.com/product-detail/C246443.html) via easyeda2kicad 1.0.1, licence spécifique non établie. Modèle USB tourné de 180° dans l’empreinte avec décalage Y −1,08 mm pour aligner les ancrages, dépassement frontal de 0,49 mm. U5 repère au nord-est. Modèles simplifiés locaux de J5 et SW1–3 selon les plans ci-dessus, sans détail de détrompage. Corps de sonde externe, vis et câbles non représentés.

Export temporaire `kicad-cli pcb export step` relu avec Open Cascade 8.0.1.1. 143 occurrences de composants, carte séparée, aucune intersection volumique des boîtes englobantes entre composants. Intersection solide J1/carte calculée nulle. Hauteur indicative au-dessus du PCB de 9,3 mm aux barrettes, 5,5 mm aux glissières et 4,8 mm au PH. Inspection des trois rendus. Audit de portabilité des neuf feuilles et des chemins locaux sans dépendance manquante. Seuls les perçages, sondes de test, pogo et électrodes sont dépourvus de corps 3D. Aucun essai physique. Maintenir les restrictions et essais sur émulateur de B avant toute cellule.

## Variantes après validation

Étude géométrique du 20 décembre, sans modification de C5. À placement fixe, même méthode que page 2, 476 croisements et 3 196 mm. En excluant GND et VLOG, 260 croisements. Les valeurs ci-dessous sont des scénarios indépendants ou cumulés comme indiqué.

| Variante | Croisements | Hors GND et VLOG | Longueur totale |
|---|---:|---:|---:|
| PB13 lit SW3 et PB3 pilote ISET3 | 456 | 245 | 3 186,6 mm |
| Idem avec SW3 sur 5–6 au lieu de 2–3 | 456 | 245 | 3 175,2 mm |
| Les deux précédentes avec PD1 sur LOAD_EN et PB8 sur USB_REQ | 447 | 239 | 3 174,2 mm |

[CH32V203, table des broches](https://doc.platan.ru/pdf/datasheets/wch/CH32V203.pdf#page=22). Avant adoption, revoir le firmware et les essais au reset. PB13 en entrée avec rappel haut, TIM1_CH1N désactivé, PB3 à zéro avant activation de la sortie, R57 conservée. Vérifier les états de la ROM et la consigne à 100 mA. L’échange PD1/PB8 nécessite aussi de requalifier la séquence avant remappage de PD1 et l’autorisation USB. Conserver PB12/BKIN, PA8/ARM_REQ et PC15. Aucun gain en vias démontré. Les 476 croisements du chevelu incluent les retours de masse modélisés par segments. Toute adoption demande une nouvelle validation.
