# E4 — Dossier de fabrication du 22 décembre 2026

**Dossier humain unique** · [Fabrication et atelier](E.pdf) · [Interface pour le développement firmware](../fabrication/Programmation.md). E3 regroupe les documents de E2 `bd2625e`. Le PDF réunit la commande p. 2, les contrôles de E1 p. 3–5, le plan p. 6, les repères p. 7–8, l’assemblage et la programmation p. 9 et la fiche individuelle p. 10. Les tables de U4 et U5 sont intégrées au Markdown de programmation. Contrôle visuel des dix pages. Les résultats KiCad, Gerbv et STEP datent de E1 `d369304`, sans nouvelle exécution.

Le [plan](E.pdf#page=6) reprend la page 1 de C6 dont D2 conserve le placement. La [table de pose](E.pdf#page=7) rapproche les valeurs et empreintes du PCB des références de BOM, 142 pièces au recto et une sonde séparée. Contrôle des quantités par référence et des 34 cathodes et couleurs avec [les canaux LED](../fabrication/Programmation.md#led). [Le brochage](../fabrication/Programmation.md#brochage) reprend B11. Contrôle ciblé des pastilles de programmation, U4, U5, points de premier allumage et réseau de tension. Utiliser les 120 kΩ et 40,2 kΩ de B11 à la place du réseau initial de A. AD de U5.37 à GND confirme 0x3C sur 7 bits selon [Lumissil, table 1](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=7).

Les [attributs Git](../../../.gitattributes) préservent les fins de ligne LF des textes livrés pour que les empreintes restent vérifiables sous Windows et Debian. En E4, les neuf fichiers extraits ont été comparés individuellement par SHA256 au contenu du ZIP D2 de E3 `fbe1820` avant son retrait. BOM et STEP inchangés. Restent à définir les plages de réception de TP2 et TP7, le format des coefficients et les commandes firmware. Les objectifs d’étalonnage restent à démontrer.

**Revue du prototype, commande suspendue.** [SPEC §7–10](../SPEC.md) · [PCB D2](../li-charger-1S.kicad_pcb) validé sur `5aee966` · [rapport D](D.md) · [accords](../STATE.md). Aucun changement des sources, du placement ou des règles. Le marquage **C6** sur la carte désigne le placement conservé. Identifier les lots comme D2 sur leur emballage pour éviter toute confusion avec D1.

[Gerbers et perçages](../fabrication/Gerbers/) · [Contrôle recto, verso et perçages](E.pdf#page=3) · [STEP](../fabrication/Li-CHARGER-1S-D2.step) · [BOM](../fabrication/BOM.csv) · [Empreintes numériques](../fabrication/SHA256SUMS). Depuis fabrication/, lancer `sha256sum -c SHA256SUMS`. Dans GerbView de KiCad, charger les sept Gerbers puis les deux fichiers de perçage Excellon PTH et NPTH du même répertoire. [Plan de montage](E.pdf#page=6) et [schéma](B.pdf) pour l’atelier. Aucun fichier de pose ni pochoir demandé.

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
- Archive initiale testée et extraite en E1. Gerbv 2.10.0, inspection des neuf couches et superpositions à 508 dpi. Comparaison de chaque centre, diamètre, métallisation et dimension orientée avec pcbnew à 0,001 mm. **306 usinages métallisés** dont 264 vias et 38 points Ø0,30, deux lumières 1,40 × 0,60 et deux 1,70 × 0,60 en G85. **Six NPTH** dont deux Ø0,60 et quatre Ø3,20 aux entraxes 90 × 88 mm.
- Aux centres des 312 usinages, présence du perçage et ouverture de masque selon le type sur les deux faces. Aucun pixel PTH hors cuivre, NPTH sur cuivre ou sérigraphie sur ouverture. Curseur sous masque continu. Résolution de 0,05 mm par pixel, sans tolérances de gravure, recalage ou modification CAM. STEP relu avec Open Cascade, 143 éléments dont la carte. [Modèles simplifiés et licences](C.md), notamment J5, glissières et pad de U1.

## Budget et montage

[Tarif d’appel JLCPCB](https://jlcpcb.com/ads/pcb-prototype) de 2 USD pour cinq cartes éligibles jusqu’à 100 × 100 mm. Objectif de 2 à 4 CHF hors port à confirmer par devis, port suisse indicatif 9 CHF. [Estimation A](A.md) de 7,73 à 34,05 CHF par carte, soit 38,65 à 170,25 CHF pour cinq avant déduction du stock, hors cinq J1, vingt condensateurs 2,2 µF, PCB, port et taxes. Aucun devis ni envoi de fichiers. [BOM source](../BOM.csv) identique à la copie, 142 pièces par carte et sonde externe en sus. Confirmer le lot BQ24074, les capacités effectives, 80 résistances 10 kΩ et cinq 4,99 kΩ 0603 ±1 %.

## Mise en service

Appliquer la fiche de test sur les cinq exemplaires. Conserver la [matrice B](B.md), les [ADR-037 et 039 à 041](../ADR.md) et les [essais thermiques D](D.md) pour la qualification. Une pointe écrêtée par le banc ne qualifie pas SYS. Aucune garantie de 1,5 A continu.

**Aucun essai physique effectué. Aucune cellule réelle avant validation des protections.** L’accord documentaire ne vaut ni commande ni qualification électrique.
