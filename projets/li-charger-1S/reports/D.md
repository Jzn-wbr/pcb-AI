# D1 — Routage du 20 décembre 2026

[Carte](../li-charger-1S.kicad_pcb) · [11 vues](D.pdf) · [DRC](DRC.rpt) · [SPEC](../SPEC.md) · [A](A.md) · [B](B.md) · [C6](C.md) · [ADR-049](../ADR.md)

**Deux couches, 98 × 96 mm, FR4 1,6 mm, cuivre nominal 35 µm par face.** Base C6 validée sur `9ce5e6c`, accord enregistré sur `845f5f3`. D1 en revue. Sérigraphie C6 conservée. Les 195 empreintes et 506 pastilles sont identiques par référence, position, orientation, face, UUID d’empreinte, numéros, tailles, formes, perçages, couches et réseaux des plages. Aucun changement du schéma, du brochage B11, de la BOM ou des contraintes.

## Puissance et température (§2, §5, §6)

Tracés explicites et recherche géométrique par liaison sur copie. Remplissage et DRC par lots. Les chemins de puissance reprennent les essais [C, tableau et calculs](C.md#puissance-et-retour-2-3-5). Référence [TI, §12.1 à 12.3 et figure 12-1](https://www.ti.com/lit/ds/symlink/bq24074.pdf#page=40). Le pad exposé rejoint VSS et quatre vias hors pâte par les broches 6 et 8. C1 et C2–7 ont chacun un via de retour sur le même polygone arrière que ces quatre vias. La branche de détection VBUS vers SW1 contourne désormais cette zone par l’ouest.

| Trajet principal | Largeur de distribution (mm) | Résistance de piste à 20 °C |
|---|---:|---:|
| J1.A9 → C1 → IN13 | 0,89 puis 1,96 | 14,4 mΩ |
| BAT2 → C2–4 → D3 → J5.2 | 1,68 puis 2,35 | 17,9 mΩ |
| J5.1 → Q9.3 puis Q9.2 → R9.1 | 1,25 puis 0,86 | 4,9 + 1,64 mΩ |
| OUT10 → C5–7 → C8.1 | 1,38 / 1,24 / 1,35 | 19,8 mΩ |

Calcul de C conservé, 0,493 mΩ par carré, étranglements compris, dont 0,25 mm aux sorties U1. A4 et les broches parallèles BAT3 et OUT11 participent aussi. À 1,5 A, les trois premières lignes seules donnent 58,3 mV et 87 mW hors composants, contacts, shunt, vias et retour. SYS passe au verso sur 6,85 mm avec deux vias, enveloppe de 509 mA de C en régime normal. Distribution commutée à 0,75 mm vers J2/J3/J4 pour 100/350/100 mA, départ LDO à 0,50 mm vers Q8. Maintenir les restrictions de B sur les défauts, en particulier F2 et les courants inverses.

**Cuivre thermique.** Dans User.1, somme des intersections des contours GND remplis avec les rectangles de C, avant perçages et hors cuivre des pistes ajouté séparément. Recto 211,0 mm² dont 176,5 communs aux quatre vias, contre 177,4 en C. Verso 296,4 mm² dont 283,6 communs, contre 342,6 au total en C. Les signaux et le départ VBUS réduisent la surface. La continuité locale est préservée. Aucune garantie de courant soutenu. Conserver l’hypothèse de 0,75 W de A, environ 271 mA à 5,5 V, cellule à 3 V et SYS à 60 mA. Mesurer U1, U2, R9, MOSFET, PTC et températures accessibles avec les charges simultanées.

## Retour de charge et mesures (§2, §3, §5)

Deux zones GND reliées, avec reprises locales aux alimentations et de part et d’autre des coupures. Le verso est fragmenté, y compris sous U4. La recommandation TI de réunion en un point est approchée par des départs distincts au shunt sur la masse commune validée en B. Il reste des chemins partagés. R9.1 et R9.2 rejoignent directement R28 et R31 en 0,15 mm au recto, sans via de puissance en série. Les deux sorties de retour R9.2 font 0,60 et 0,90 mm. TG2 et TG3 sont repris au recto vers R9.2 et C11.2, avec exclusions de plan sur les deux faces. Ne pas y injecter de courant. Départs de mesure J5 vers R32 et R34 groupés au verso. Vérifier le décalage TG2–TG3 en charge et décharge, les parasites et la calibration. Sur 20 mΩ, 1 mV vaut 50 mA, donc 0,6 mV équivalent en entrée consommerait tout l’objectif de 30 mA.

**Contrôle géométrique du retour.** Une bande continue sur une seule face comme dans l’essai de C ne représente plus le trajet court. Chemin vérifié de R9.2 à J1.S1, coordonnées en mm depuis le coin supérieur gauche, verso en premier, changement de face à chaque via intermédiaire.

| x, y de départ → arrivée | Largeur testée (mm) | Longueur (mm) |
|---|---:|---:|
| 70,05 / 59,55 → 68,7 / 57,65 | 2,00 | 2,46 |
| → 64 / 55,2 | 0,95 | 5,71 |
| → 52,4 / 49,6 | 2,00 | 15,00 |
| → 37,25 / 47,1 | 0,80 | 16,19 |
| → 25,2 / 37,6 | 0,80 | 19,89 |
| → 19,6 / 35,8 | 1,00 | 6,35 |
| → 6,29 / 42,325 | 1,90 | 16,66 |

Reproduction sur les polygones KiCad remplis avant perçage, grille 0,05 mm dans la boîte de chaque segment élargie de 8 mm. Garder les centres distants du bord de plus du demi-couloir + 0,04 mm, tester la connexité orthogonale puis mesurer le plus court chemin à huit voisins. Recherche plafonnée à 2 mm. Ces bandes idéalisées donnent 37 mΩ, soit 55 mV à 1,5 A. À titre de sensibilité, un fût de 1,6 mm à Ø0,30 et métallisation supposée de 20 µm ferait environ 1,46 mΩ, soit 15 mV pour sept traversées à 1,5 A. Des vias et surfaces en parallèle répartissent le courant. Ni borne garantie ni calcul de densité locale. Mesurer aussi la chute J1–R9 et les échauffements avant de retenir un régime continu.

## Signaux et inspection (§3, §4, §7–10)

- 1 180 segments, 2 283 mm au recto et 1 320 au verso, branches comprises. 266 vias traversants dont 116 GND et 14 VLOG. 256 en 0,60/0,30 et dix en 0,50/0,30 en quinconce au sud de U5, anneaux de 0,15 et 0,10 mm. Contrôle après relecture des deux couches, diamètre, trou et réseau. Sorties U5 à 0,10 mm sur ces dix départs, autres signaux généralement 0,11 à 0,18. Les 34 cathodes totalisent 877 mm contre 723 directs, avec 32 vias. Les obstacles du QFN, des anodes et des rappels imposent les détours. CHARGE_ON_N, 109 mm cumulés et dix vias entre interrupteur, logique et MCU, est une commande lente. Vérifier son niveau au reset et sur commutation.
- USB-C sans données, aucune paire à impédance imposée, aucun circuit RF ni convertisseur à découpage. CC1/2 atteignent D1 avant les résistances. Après division, 78 et 80 mm, deux vias par voie. I²C 60,6 et 60,7 mm, quatre vias par ligne. Contrôler fronts, couplage et transitions de source. Conserver [LED.csv](LED.csv) et [MCU.csv](MCU.csv). Firmware absent.
- [Géométrie tactile de C](C.md), cinq départs recto 0,14 mm sans via, 39,4 / 29,1 / 18,9 / 13,4 / 20,8 mm. TKEY intact, aucune piste étrangère sous les électrodes et aucun masque ouvert dessus. Dégagement des plans réduit près des sorties du MCU. Vérifier sensibilité, humidité, ESD et immunité aux LED et à l’USB.
- [Vues inspectées](D.pdf) en perspective et assemblage p. 1–3, cuivre p. 4–5, composites p. 6–7, ouvertures du masque p. 8–9, sérigraphie p. 10–11. Dessous vu de l’extérieur, miroir horizontal, USB à droite. Vérifier sur carte les pointes, trous de test après HASL, repères et modèles simplifiés de C.

## Reprise

KiCad 9.0.2, ERC vierge et [DRC final](DRC.rpt) sans erreur, avertissement, connexion ouverte ou écart de parité. [Projet](../li-charger-1S.kicad_pro) inchangé et [profil](../li-charger-1S.kicad_dru) identique à [l’original](../rules/JLCPCB-2L-1oz.kicad_dru), SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. Recherche complémentaire des espacements inférieurs à 0,25 mm entre segments du même réseau, hors raccords immédiats. Les sept rapprochements résiduels concernent des coudes ou raccordements locaux (CC2, SCL, BAT− et USB_REQ), sans deux pistes indépendantes parallèles. Confirmer le procédé [JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities), les vias couverts près des plages, le masque du QFN et la finition avant commande.

Depuis le dossier du projet, relancer `kicad-cli pcb drc --all-track-errors --schematic-parity --exit-code-violations -o /tmp/D.rpt li-charger-1S.kicad_pcb`. Préserver les 14 contacts propres au PCB, les exclusions, les remplissages et les réservations User.1/2. **Attendre validation avant E.** Aucun fichier de production ni essai physique. Respecter [les essais sur émulateur et limites de B](B.md) et ADR-037, 039 à 041 avant toute cellule réelle.
