# D3 — Revue du routage C7 du 22 décembre 2026

**C7 validée sur `9eb640e`, B12 sur `a03308e`, A13 sur `90b65e6`.** Aucun changement du PCB en D3. La géométrie de référence est celle de D2 (`5aee966`) avec les modifications déjà contrôlées en [C7](C.md). Les [vues](D.pdf) sont à jour. Les exports E8 et la programmation correspondante sont obsolètes.

[Carte](../kicad/li-charger-1S.kicad_pcb) · [11 vues](D.pdf) · [DRC](DRC.rpt) · [SPEC](../SPEC.md) · [A](A.md) · [B](B.md) · [C7](C.md) · [ADR-050](../ADR.md)

**Résultat.** FR4 1,6 mm, 98 × 96 mm, deux couches de 35 µm. La comparaison à D2 repose sur le maintien de toutes les pistes, vias et exclusions lors du changement de format de C1, C8, C9 et C15. Les seuls écarts significatifs de remplissage sont localisés au recto autour de ces quatre composants, voir [mesures C7](C.md). Inspection des huit plages sur les cuivres, les composites et le masque. Les 14 raccords de piste sont en contact, sans branche morte. Le plus faible recouvrement piste–plage est de 0,086 mm² à C15.1 et le jeu des quatre plages actives au plan GND est de 0,2005 mm pour 0,20 mm demandé. Calcul par intersection des segments élargis à leur largeur réelle avec les rectangles arrondis de rayon 0,225 mm, puis distance aux contours remplis. Les axes restent 0,275 mm à l’intérieur des plages. Une reprise pour les recentrer introduirait un détour ou un déplacement du tronc sans améliorer le contact. Surveiller à la refusion la dissymétrie thermique de C8 sur la branche de 1,35 mm.

**Valeurs hors kit, question après C7.** [BOM A13](../BOM.csv) maintenue pour deux ou trois cartes sans ajout. [TI §8, §8.5 et équations 1–2](https://www.ti.com/lit/ds/symlink/bq24074.pdf). Les calculs ci-dessous changent une seule valeur à la fois, sauf le pont OPA2. Ils expliquent le choix de conception et ne constituent pas des variantes validées.

- R20 8,66 kΩ et R24 1,21 kΩ. Le minimum de la résistance équivalente au code 15 vaut 0,99 divisé par la somme des conductances nominales. Avec 7,5 kΩ en R20 ou 1 kΩ en R24, il tombe respectivement à 588 ou 538 Ω contre 590 Ω minimum. 10 kΩ seul au reset dépasse les 8,9 kΩ permis. 1,8 kΩ en R24 abaisserait la consigne haute à 1,242 A.
- R23 2,43 kΩ. Avec 3 kΩ, les codes 3 et 4 seraient espacés d’environ 18 mA au lieu de 88 mA et le maximum passerait de 1,483 à 1,413 A. R8 3,48 kΩ. Avec 3 kΩ en parallèle sur 1,8 kΩ, la limite haute de courant d’entrée atteindrait 1,544 A au lieu de 1,465 A, au-dessus des 1,5 A recommandés. Avec 4,7 kΩ, cette limite haute tomberait à 1,335 A.
- R32/R34 120 kΩ. À 9,5 V de vérification, PA4 hors tension avec 100 kΩ et 33 kΩ monterait à 0,331 V contre 0,30 V maximum. Un pont de 200 kΩ et 51 kΩ sur les deux branches ramènerait PA4 à 0,178 V mais réduirait le gain de 0,275 à 0,255. Une variation de fuite différentielle de 100 nA consommerait à elle seule les 20 mV du budget, contre 12 mV avec 120 kΩ. Ce changement exigerait de revoir la mesure et la calibration en A et B.

## Comparaison après remplissage

C6 est un essai de placement avec routage partiel. Les tirets désignent les grandeurs sans référence comparable. Longueurs cumulées en mm, y compris les branches. Les surfaces comptent les zones seules avant perçage.

| Critère | C6 | D1 | D2 et D3 |
|---|---:|---:|---:|
| Retour étudié, largeur / longueur | 2 / 74,35 | 0,8 à 2 / 82,26 | 2 / 73,39 |
| Changements de face intermédiaires | 0 | 6 | 0 |
| Bande seule à 20 °C, mΩ / mV à 1,5 A | 18,3 / 27,5 | 37 / 55 | 18,1 / 27,1 |
| GND sous U4, recto / verso sur 49 mm² | — | 35 / 52 % | 6 / 71 % |
| U1, GND arrière total / commun aux 4 vias, mm² | 342,6 / — | 296,4 / 283,6 | 301,3 / 301,3 |
| U1, recto commun aux 4 vias, mm² | 177,4 | 176,5 | 176,5 |
| Pistes totales / verso | — | 3 603 / 1 320 | 3 613 / 1 237 |
| Vias totaux / GND / VLOG | — | 266 / 116 / 14 | 264 / 107 / 12 |
| CC1 et CC2, longueur (vias) | — | 78,0 (2) / 80,4 (2) | 78,4 (6) / 75,5 (4) |
| SCL et SDA, longueur (vias) | — | 60,6 (4) / 60,7 (4) | 55,8 (4) / 59,8 (4) |
| CHARGE_ON_N, longueur (vias) | — | 109,5 (10) | 114,2 (9) |
| PA9 et PA10, longueur (vias) | — | 22,7 (2) / 18,2 (4) | 37,4 (4) / 40,7 (6) |
| Croisements projetés de signaux sous les pistes tactiles | — | 6 | 0 |

## Puissance et retour (§2, §3, §5)

Tracés explicites et recherche géométrique par liaison sur copie, contraintes de passage avant connexion des signaux, remplissages et DRC par lots. Coordonnées en mm depuis le coin supérieur gauche, x vers la droite et y vers le bas. Le verso sert de référence. Le retour passe par (70,05 / 59,55), (64 / 54,3), (12 / 54,3), **(9 / 50)** et J1.S1 (6,29 / 42,325). Ce dernier coude évite la découpe proche de J1. Le segment direct depuis x = 12 ne laisserait que 0,476 mm d’un côté. Distance minimale de l’axe corrigé au bord des polygones remplis de 1,016 mm. Aucun signal ni via étranger dans la bande. Les huit traversées signalées sur l’axe horizontal de D1 ont disparu du verso.

Mesure de D2 arrêtée à S1 comme D1, l’étude C6 historique mentionne aussi A12. La différence de quelques dixièmes de mΩ avec C6 n’est pas significative. La bande idéale donne 0,493 × 73,39 / 2 = 18,1 mΩ. Les trous GND locaux, les accès aux plages et les chemins parallèles modifient la distribution. Un fût de 1,6 mm à Ø0,30 mm et métallisation supposée de 20 µm ajoute environ 1,46 mΩ s’il porte seul le courant. Deux départs R9.2 de 0,60 et 0,90 mm. Répartition inconnue.

| Trajet principal | Largeur de distribution (mm) | Résistance de piste à 20 °C |
|---|---:|---:|
| J1.A9 → C1 → IN13 | 0,89 puis 1,96 | 14,4 mΩ |
| BAT2 → C2–4 → D3 → J5.2 | 1,68 puis 2,35 | 17,9 mΩ |
| J5.1 → Q9.3 puis Q9.2 → R9.1 | 1,25 puis 0,86 | 4,9 + 1,64 mΩ |
| OUT10 → C5–7 → C8.1 | 1,38 / 1,24 / 1,35 | 19,8 mΩ |

Calcul de C conservé, 0,493 mΩ par carré, étranglements compris, dont 0,25 mm aux sorties U1. A4 et les broches parallèles BAT3 et OUT11 participent aussi. À 1,5 A, les trois premières lignes seules donnent 58,3 mV et 87 mW hors composants, contacts, shunt, vias et retour. SYS passe au verso sur 6,85 mm avec deux vias, enveloppe de 521 mA (350 + 171 mA, soit 10,32 mV sur 19,8 mΩ hors vias) en régime normal. Distribution commutée à 0,75 mm vers J2/J3/J4 pour 100/350/100 mA, départ LDO à 0,50 mm vers Q8. Maintenir les restrictions de B sur les défauts, en particulier F2 et les courants inverses.

À 1,5 A, pistes et bande de retour donnent ensemble 85,4 mV et 128 mW. Ajouter le shunt (30 mV) et Q9 (jusqu’à 72 mV à 25 °C selon A), soit environ 187 mV avec ce budget Q9, hors chargeur, contacts, cordons et fûts. Aucune marge garantie sur l’ensemble faute de résistances de contact mesurées. Pour les sorties et le fonctionnement sur batterie, conserver les budgets PTC, PMOS et BQ de [A](A.md). Vérifier en charge, sur batterie seule et à l’amorçage par D2, sans confondre la diode D2 avec la révision.

## Dissipation (§5–6)

[TI BQ24074, §12.1 à 12.3, figure 12-1](https://www.ti.com/lit/ds/symlink/bq24074.pdf#page=40). Dans User.1, rectangles de 16 × 19 et 22 × 16 mm de C6, le détour de VBUS à l’ouest et la reprise de CC1 libèrent du cuivre. Le même polygone arrière dessert les quatre vias thermiques, C1 et les six retours C2–7. Les quatre vias restent hors pâte pour la refusion sur plaque. Les deux passages de l’EP par 6 et 8 passent de 0,38 à 0,39 mm, puis 0,54 mm en sortie et 0,58 entre vias. À 0,44 mm dans le passage contraint, les jeux descendaient sous 0,15 mm.

Il manque encore 41,3 mm² au verso par rapport à l’essai partiel de C6, notamment pour CHG, PGOOD et USB_REQ. Le gain sur la section au goulot n’est que de 2,6 %. Les 3,84 W théoriques avant limitation dépassent le budget de 0,75 W de A, soit environ 264 mA à 5,5 V, cellule à 3 V et SYS à 74 mA. Ne pas garantir 1,5 A continu. Mesurer sur émulateur U1, U2, R9, MOSFET, PTC et surfaces accessibles sous charges simultanées.

## Référence et mesures (§2–4)

- Sous U4, carré de 7 mm centré en (64 / 69), les sorties passent au recto et les transitions restent en périphérie. Sur les 34,92 mm² de GND arrière, 33,89 appartiennent à la partie principale dans le carré. Le rectangle x = 62,25 à 66,47 et y = 66,90 à 71,35 est intégralement rempli. Le centre reste relié au via de C11 (63,625 / 76) et à ceux de C12 et C13 après retrait géométrique de 0,25 mm sur chaque bord. Le décalage de NRST de 0,31 mm à gauche a rétabli ce passage vers VSSA. Le retour C14 rejoint aussi le plan, avec moins de marge. Pas de fente traversant le centre. Le recto perd du remplissage.
- R9.1 → R28 et R9.2 → R31 au recto, 0,15 mm. L’exclusion atteint x = 69,65, soit 0,225 mm à l’intérieur de R9.2. D1 rejoignait le plan 0,425 mm trop tôt. Sur D2 et D3, distance minimale de 0,175 mm entre la zone et l’ensemble piste de mesure et plage R31.2 jusqu’au bord du shunt. Aucun autre via ou tracé GND sur ce départ. TG2 et TG3 isolés des zones sur les deux faces, reliés à R9.2 et C11.2. Ne pas y injecter de courant.
- La masse commune de B ne matérialise pas une étoile stricte au sens de TI. Le courant de charge a son couloir au nord, indépendant du départ Kelvin. Il subsiste un gradient possible entre R9 et U4. À 20 mΩ, 0,6 mV ramené au shunt consomme les 30 mA d’erreur admissible, soit seulement 0,4 mΩ commun à 1,5 A si entièrement couplé. Mesurer TG2–TG3 et l’erreur réelle après calibration dans les deux sens. Conserver les prises J5 vers R32/R34 et contrôler ±20 mV.

## Signaux, optimisation et revue (§3–4, §7–10)

La passe globale D3 confirme les arbitrages précédents. Les détours vers les grilles et les cathodes restent préférables à couper le retour GND, la zone tactile ou les prises analogiques. Le périmètre modifié ne touche aucune de ces branches. Après une première connexion complète à 3 670 mm et 279 vias, reprise simultanée des sorties de U4, de PGOOD, de la traversée VLOG/USB_REQ et de CHARGE_ON_N avec ISET2. Économie de 57 mm et 15 vias sur cet essai. PGOOD passe de 113,3 à 69,0 mm. TS revient à 40,4 mm et deux vias. La priorité au retour coûte six vias supplémentaires sur CC par rapport à D1. Les autres vias hors GND et VLOG passent de 136 à 145. Les 34 cathodes gardent 32 vias, 877 mm cumulés. La tentative de suppression par paire à voisinage fixé n’a trouvé que deux chemins recto, tous deux au-delà de 160 mm pour une seule LED.

- Proximité mesurée par longueur d’axe à moins de 0,5 mm d’un autre axe, sans inclure les largeurs. CC1/CHARGE_ON_N sur la même face passe de 2,7 à 0 mm avec cette convention, différente des 20,7 mm de la revue externe. SCL/ARM passe de 14,2 à 0 mm, CC2/LOAD_EN en projection de 16,3 à 0. TS reste proche en projection de LED_SDB sur 5,4 mm. Vérifier autour des changements d’état, notamment CC et ISET2. Le rapprochement ne prédit pas l’amplitude du bruit.
- Départs tactiles PA0/1/2/3/5 au recto en 0,14 mm, sans via, longueurs de 39,4 / 29,1 / 18,9 / 13,4 / 20,8 mm. Contrôle des deux couches jusqu’aux électrodes, y compris PA4 sous PA5 en D1. Masque intact sur TKEY. Vérifier humidité, ESD, LED et transitions USB.
- USB-C sans données, aucune paire à impédance imposée, RF ou découpage. Reprises de masse ajoutées près des transitions I²C. Distance au via ou trou GND le plus proche de 0,95 à 4,14 mm sur SCL et 1,06 à 2,56 mm sur SDA. Le passage dense au droit de U5 reste le plus éloigné sur SCL. Contrôler fronts et immunité.
- Pas de nouveau déplacement nécessaire pour rétablir le retour, le centre de U4 et le Kelvin. Si le placement est rouvert, conserver D1 de protection et R1/R4 au port, étudier R2/R3 et R5/R6 près de PA6/PB0 pour raccourcir les nœuds à environ 30 kΩ (43 kΩ en parallèle avec 100 kΩ). Cela rallongerait les CC avant division. R56 reste à 26,8 mm directs de PB2 selon C6, ISET2 atteint 49,2 mm cumulés contre 40,4 en D1. Vérifier BOOT1 au reset et en ROM. Garder [MCU.csv](MCU.csv) et [LED.csv](LED.csv). Firmware absent.

## Contrôles et reprise

KiCad CLI 10.0.1 Windows sur copie isolée, cible Debian 9.0.2 non disponible. Contrôles de D3 après rechargement de C7, ERC et [DRC](DRC.rpt) vierges, parité vérifiée. [Projet](../kicad/li-charger-1S.kicad_pro) inchangé et [profil](../kicad/li-charger-1S.kicad_dru) identique à [l’original](../kicad/rules/JLCPCB-2L-1oz.kicad_dru), SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. Relancer depuis `kicad/` `kicad-cli pcb drc --refill-zones --severity-all --all-track-errors --schematic-parity --exit-code-violations -o /tmp/D.rpt li-charger-1S.kicad_pcb`.

1 205 segments. Minimum passé de 0,10 à 0,12 mm. Signaux courants 0,12 à 0,18 mm. Après relecture, 254 vias traversants de 0,60/0,30 et dix de 0,50/0,30 en quinconce au sud de U5. Couronnes de 0,15 et 0,10 mm. Les trois distances sous 0,25 mm sur SDA, CC1 et BAT− traversent du cuivre continu ([rectificatif E](E.md#rectificatif-des-trois-espacements)). Minimum trou–plage CMS de même réseau de 0,125 mm aux Q13–16. Confirmer [les capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities), vias couverts, masque QFN et finition avant commande. Répartition exclusive par réseau, 107 GND dont les quatre vias thermiques de U1, 12 VLOG, 16 sur les quatre rails VBUS, BAT, BAT_NEG_CONN et SYS_RAW, 129 autres liaisons dont les cathodes. Distances recalculées sur les polygones remplis, de l’axe du retour arrière au bord 1,016 mm minimum, des centres TG2/TG3 aux zones 0,73 mm sur les deux faces, du cuivre R31.2 et de sa piste au plan 0,175 mm jusqu’au bord de R9.2.

[Vues inspectées](D.pdf), assemblage p. 1–3, cuivre p. 4–5, composites p. 6–7, ouvertures du masque p. 8–9 et sérigraphie p. 10–11. Dessous vu de l’extérieur, miroir horizontal, USB à droite. Vérifier les pointes après HASL et les modèles simplifiés de C. Préserver les 14 contacts propres au PCB, les exclusions et User.1/2. Cartouche C7 au recto. La signature au verso désigne la base historique. En E, reprendre la BOM et les conversions de B12, les ouvertures 0603 et le pochoir, les réserves fournisseur et les essais de B. Vérifier les capacités des kits sous tension avant fabrication. Aucune cellule réelle avant qualification sur émulateur.
