# E1 — Dossier de fabrication du 21 décembre 2026

**Revue du prototype, commande suspendue.** [SPEC §7–10](../SPEC.md) · [PCB D2](../li-charger-1S.kicad_pcb) validé sur `5aee966` · [rapport D](D.md) · [accords](../STATE.md). Aucun changement des sources, du placement ou des règles. Le marquage **C6** sur la carte désigne le placement conservé. Identifier les lots comme D2 sur leur emballage pour éviter toute confusion avec D1.

[ZIP de production](../fabrication/Li-CHARGER-1S-D2.zip) · [Contrôle recto, verso et perçages](../fabrication/Controle-D2.pdf) · [STEP](../fabrication/Li-CHARGER-1S-D2.step) · [BOM](../fabrication/BOM.csv) · [Empreintes numériques](../fabrication/SHA256SUMS). Depuis fabrication/, lancer `sha256sum -c SHA256SUMS`. Le ZIP seul contient les sept Gerbers et deux Excellon du circuit nu. [Plan de montage](C.pdf#page=1) et [schéma](B.pdf) pour l’atelier. Aucun fichier de pose ni pochoir demandé.

## Paramètres et points à confirmer avant commande

Cinq cartes individuelles identiques, FR4 98 × 96 mm, 1,6 mm ±10 %, deux couches 1 oz (35 µm nominaux), fraisage rectangulaire, masque vert et sérigraphie blanche sur les deux faces. Vias couverts des deux côtés, conserver les ouvertures des points de mesure. Éviter tout ajout de numéro sur le curseur, les graduations ou les contacts. Aucun panneau, impédance contrôlée ou remplissage de via requis.

[Capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) relues le 21 décembre. [Profil et limites de C](C.md). Piste minimale 0,12 mm pour 0,10 publié, vias 0,50 ou 0,60 sur 0,30 mm, lumières ≥0,50 mm et longueur ≥2 largeurs satisfaites. J1 à la limite de 0,20 mm près des pions. U5 au pas de 0,40 mm, plages de 0,25 mm, intervalle nominal 0,15 mm, au minimum CMS entre réseaux. Pont vert minimal publié de 0,10 mm. Demander le maintien des ponts et la confirmation de planéité du HASL sans plomb pour les QFN et l’appui sur plaque. Si refus, chiffrer ENIG et soumettre le surcoût avant de changer de finition. Vérifier aussi le centrage des pointes après finition.

**Réserve de fabricabilité.** JLCPCB indique 0,25 mm entre pistes du même réseau. D2 présente trois jeux inférieurs entre segments proches d’un coude au recto. Repères en mm depuis le coin haut gauche, x vers la droite, y vers le bas.

| Réseau | Jeu en mm | Zone à montrer au fabricant |
|---|---:|---|
| I2C_SDA | 0,155 | 46,65 / 29,3 |
| CC1_ADC6 | 0,200 | 13,7 / 34,8 |
| BAT_NEG_CONN | 0,220 | 84,5 / 57,5 |

Mesure de D par distance entre axes moins les demi-largeurs, hors raccords directs et segments reliés par un seul segment. Un résidu de cuivre peut fermer une encoche du même potentiel. Faire confirmer ces géométries et les 0,125 mm entre trou de via et plage CMS de même réseau à Q13–16, où une ouverture de masque pourrait drainer la brasure. En cas de refus, rouvrir D, refaire la revue et régénérer E. Aucun accord fabricant obtenu. Le DRC seul ne tranche pas ces points.

## Contrôle du lot numérique

- KiCad 9.0.2. [Projet](../li-charger-1S.kicad_pro) inchangé, [profil actif](../li-charger-1S.kicad_dru) identique à [l’original](../rules/JLCPCB-2L-1oz.kicad_dru), SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. ERC vierge. DRC avec `--all-track-errors --schematic-parity --exit-code-violations` sur D2 puis après remplissage par ZONE_FILLER sur copie, zéro violation, connexion manquante ou écart de parité. Le recalcul modifie des sommets de polygones. Exports exclusivement depuis D2 rempli tel que validé.
- `kicad-cli pcb export gerbers` avec `--no-x2 --no-netlist --disable-aperture-macros`, cuivre, masque et sérigraphie de chaque face et Edge.Cuts. `pcb export drill --excellon-separate-th --excellon-oval-format alternate`. Gerbers absolus 4.6 et Excellon décimaux en mm, origine commune, sans miroir. Contour X 100 à 198 et Y −151 à −55. Verso retourné uniquement pour le PDF.
- ZIP testé et extrait. Gerbv 2.10.0, inspection des neuf couches et superpositions à 508 dpi. Comparaison de chaque centre, diamètre, métallisation et dimension orientée avec pcbnew à 0,001 mm. **306 usinages métallisés** dont 264 vias et 38 points Ø0,30, deux lumières 1,40 × 0,60 et deux 1,70 × 0,60 en G85. **Six NPTH** dont deux Ø0,60 et quatre Ø3,20 aux entraxes 90 × 88 mm.
- Aux centres des 312 usinages, présence du perçage et ouverture de masque selon le type sur les deux faces. Aucun pixel PTH hors cuivre, NPTH sur cuivre ou sérigraphie sur ouverture. Curseur sous masque continu. Résolution de 0,05 mm par pixel, sans tolérances de gravure, recalage ou modification CAM. STEP relu avec Open Cascade, 143 éléments dont la carte. [Modèles simplifiés et licences](C.md), notamment J5, glissières et pad de U1.

## Budget et montage

[Tarif d’appel JLCPCB](https://jlcpcb.com/ads/pcb-prototype) de 2 USD pour cinq cartes éligibles jusqu’à 100 × 100 mm. Objectif de 2 à 4 CHF hors port à confirmer par devis, port suisse indicatif 9 CHF. [Estimation A](A.md) de 7,73 à 34,05 CHF par carte, soit 38,65 à 170,25 CHF pour cinq avant déduction du stock, hors cinq J1, vingt condensateurs 2,2 µF, PCB, port et taxes. Aucun devis ni envoi de fichiers. [BOM source](../BOM.csv) identique à la copie, 142 pièces par carte et sonde externe en sus. Confirmer le lot BQ24074, les capacités effectives, 80 résistances 10 kΩ et cinq 4,99 kΩ 0603 ±1 %.

## Mise en service sur chacun des cinq exemplaires

1. Identifier la carte et consigner les relevés. Contrôler à réception masque, trous et polarité PH. Vérifier la coupure avant fermeture des trois MSS22D18. Refusion dessus selon les profils des lots, ancrages traversants à contrôler. Examiner ponts, orientations selon [LED.csv](LED.csv), mouillage et pads cachés des QFN par radiographie si disponible. Préserver les quatre vias hors pâte de U1 selon [TI, fig. 12-1](https://www.ti.com/lit/ds/symlink/bq24074.pdf#page=40).
2. Hors tension, vérifier continuités et absence de court-circuit des rails selon [B](B.md). Ne pas ponter BAT− et GND par les instruments. Sans cellule ni charge externe, CHARGE OFF, NTC ON, alimentation USB-C 5 V limitée à 100 mA au départ. Arrêter en cas de limitation persistante, échauffement ou tension anormale. Contrôler TP2, TP5, TP7 et TP12 par rapport à TP1 selon B, CE ≥1,4 V en OFF.
3. **Firmware absent.** Avant essais fonctionnels, versionner sources, compilation et image vérifiée selon [MCU.csv](MCU.csv). Pogo JTP1–6, GND, VLOG en mesure seule, TX et RX cible croisés, BOOT0, NRST. Adaptateur haute impédance hors VLOG. En OFF, BOOT0 haut et PB2 bas avant libération du reset, identifier la ROM, écrire et vérifier par wchisp selon [A](A.md). Relâcher BOOT0 et réinitialiser. Contrôler PC15 en entrée, ISET à zéro et CE en OFF même logiciel figé.
4. Émulateur isolé limité uniquement. Appliquer [SPEC §2–6](../SPEC.md), [matrice B](B.md) et [ADR-037, 039–041](../ADR.md). Tester inversion dans les deux ordres, perte USB et réarmement, NTC, absence, coupure pack et défauts de chaque sortie. Arrêter avant toute limite composant. Une pointe écrêtée par le banc ne qualifie pas SYS. Calibrer tension et courant dans les deux sens, vérifier ±20 mV et ±30 mA, TG2–TG3 sans injection, CC, tactile et affichages. Mesurer températures stabilisées et déclassement selon [D](D.md). Aucune garantie de 1,5 A continu.

**Aucun essai physique effectué. Aucune cellule réelle avant validation des protections.** L’accord sur ce dossier ne vaut ni commande ni qualification électrique.
