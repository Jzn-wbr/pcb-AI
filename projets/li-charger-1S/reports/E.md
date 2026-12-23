# E9 — Fabrication du 22 décembre 2026

**Dossier E9 validé le 22 décembre 2026 sur `0c82343`. Commande suspendue.** [D3](D.md) validée sur `82e1d6e0fbfd146b523d62195478259035e92916`, après [A13](A.md), [B12](B.md) et [C7](C.md). [SPEC](../SPEC.md) · [accords](../STATE.md) · [dossier atelier](E.pdf) · [archive fabricant](../fabrication/Gerber.zip).

Cinq circuits nus identiques, deux ou trois montages manuels selon ADR-053. Les fichiers E8 ne conviennent plus. Conserver le dessin accepté, le recto C7 et le groupe hirondelle de 252 polygones. Seul le texte SHA au verso change depuis D3. Le retour au texte précédent restitue exactement le blob Git validé. Le marquage `github : Jzn-wbr/pcb-AI` et `SHA 82e1d6e0fbfd` désigne la base propre avant marquage, distincte du commit de livraison. Lecture extérieure vérifiée sur [l’agrandissement](E.pdf#page=4), hauteur 1 mm, trait 0,16 mm. Même emplacement hors curseur et fixations. Finesse des fleurs et vides du dessin inchangés depuis E7, à contrôler sur tirage avec les rondelles et le tactile.

[Gerbers et perçages](../fabrication/Gerbers/) · [Contrôle recto, verso et perçages](E.pdf#page=3) · [STEP](../fabrication/Li-CHARGER-1S-D3.step) · [BOM](../fabrication/BOM.csv) · [Empreintes numériques](../fabrication/SHA256SUMS). Depuis fabrication/, lancer `sha256sum -c SHA256SUMS`. Dans GerbView de KiCad, charger les huit Gerbers puis les deux fichiers de perçage Excellon PTH et NPTH du même répertoire. [Plan de montage](E.pdf#page=6) et [schéma](B.pdf) pour l’atelier. Pochoir recto inclus. Aucun fichier de placement machine demandé.

## Paramètres et points à confirmer avant commande

Cinq cartes individuelles identiques, FR4 98 × 96 mm, 1,6 mm ±10 %, deux couches 1 oz (35 µm nominaux), fraisage rectangulaire, masque vert et sérigraphie blanche sur les deux faces. Vias couverts des deux côtés, conserver les ouvertures des points de mesure. Éviter tout ajout de numéro sur le curseur, les graduations ou les contacts. Aucun panneau, impédance contrôlée ou remplissage de via requis.

[Capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) relues le 21 décembre. [Profil et limites de C](C.md). Piste minimale 0,12 mm pour 0,10 publié, vias 0,50 ou 0,60 sur 0,30 mm, lumières ≥0,50 mm et longueur ≥2 largeurs satisfaites. J1 à la limite de 0,20 mm près des pions. U5 au pas de 0,40 mm, plages de 0,25 mm, intervalle nominal 0,15 mm, au minimum CMS entre réseaux. Pont vert minimal publié de 0,10 mm. Demander le maintien des ponts et la confirmation de planéité du HASL sans plomb pour les QFN et l’appui sur plaque. Finition retenue le 22 décembre 2026 selon [ADR-051](../ADR.md) — HASL sans plomb. En cas de refus, demander une décision avant tout changement. Vérifier aussi le centrage des pointes après finition.



## Contrôles numériques

- KiCad 10.0.1 Windows. Debian 9.0.2 non testé pour E9. Projet inchangé et profil DRC SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. Sur copie isolée, ERC et DRC toutes sévérités avec code de retour sur violation, DRC avec `--refill-zones --save-board --all-track-errors --schematic-parity`. Aucun défaut, manque de connexion ou écart de parité. Différence symétrique des polygones remplis par zone après union, 0 mm² pour chacune des deux zones. Export depuis le [PCB enregistré](../kicad/li-charger-1S.kicad_pcb), sans réécriture par KiCad 10.
- `kicad-cli pcb export gerbers --no-x2 --no-netlist --disable-aperture-macros` sur F.Cu, B.Cu, F.Mask, B.Mask, F.Paste, F.SilkS, B.SilkS et Edge.Cuts. Gerber absolu 4.6 mm. `pcb export drill --excellon-separate-th --excellon-oval-format alternate --excellon-units mm --excellon-zeros-format decimal`. Origine commune, aucun miroir. Contour X 100 à 198, Y −151 à −55 mm. Comparaison aux mêmes exports avant signature hors dates et identification du projet temporaire, seul B.SilkS diffère.
- Gerbv 2.10.0 sous Ubuntu, dix rendus de même origine à 1 016 dpi (0,025 mm/pixel). Superpositions [p. 3 à 5](E.pdf#page=3). Comparaison des centres, dimensions orientées et métallisation avec les pastilles et vias du PCB au millième de mm. 306 PTH dont 264 vias et 38 points Ø0,30 et quatre G85 horizontaux sur J1 (deux 1,40 × 0,60 et deux 1,70 × 0,60). Six NPTH dont deux Ø0,60 et quatre Ø3,20. Aucun pixel PTH hors cuivre, NPTH sur cuivre ou sérigraphie sur ouverture. Points ouverts des deux côtés, centres de vias couverts. Cette inspection complète les mesures géométriques de D3 sans garantir la gravure ni le recalage.
- [Pochoir](../fabrication/Gerbers/li-charger-1S-F_Paste.gtp) recto seul. 445 pastilles, 441 centres distincts après les quatre paires superposées de J1. Quatre fenêtres sur chacun des pads thermiques de U1 et U5. Dépôt confirmé aux centres, y compris sur C1, C8, C9 et C15 en 0603. Aucun pixel de pâte hors cuivre exposé ou sur perçage. Aucun dépôt sur les contacts de test ou le curseur. ZIP extrait sous /tmp, dix fichiers à la racine identiques octet par octet. Quinze empreintes finales. STEP exporté par `pcb export step`, 143 occurrences au premier niveau avec la carte. Modèles simplifiés selon C, sans validation mécanique physique.

### Trois espacements du recto

Les mesures historiques entre axes moins les demi-largeurs ignoraient les raccords. Les lignes ci-dessous restent occupées par du cuivre du même réseau sur le [tracé final](../fabrication/Gerbers/li-charger-1S-F_Cu.gtl).

| Réseau | Distance initiale (mm) | Cuivre traversé sur le recto |
|---|---:|---|
| I2C_SDA | 0,155 | Pastille 2 de R39 |
| CC1_ADC6 | 0,200 | Pastille 1 de R3 et raccord horizontal |
| BAT_NEG_CONN | 0,220 | Piste de 0,15 mm vers TP4, raccordée à celle de 1,25 mm |

Contrôle local dans KiCad puis sur le rendu Gerbv à 1 016 dpi (0,025 mm par pixel). Depuis le coin supérieur gauche en mm, x vers la droite et y vers le bas, vérifier x = 46,65 de y = 29,175 à 29,45, y = 34,8 de x = 13,50 à 13,85 et x ≈ 85 de y = 57,05 à 57,97. Cette vérification ne couvre pas tous les espacements de la carte.

**Q13 à Q16 — vias conservés en place selon ADR-051.** Faire confirmer au fabricant la couverture des vias GND proches des pastilles 2. Le bord du trou est à 0,125 mm de la plage CMS. Le masque sépare le trou de la plage sur le tracé. Conserver cette géométrie au contrôle CAM selon la décision antérieure. En cas de refus, rouvrir D, refaire la revue et régénérer E. Aucun accord fabricant obtenu.



## Montage et stock

[Plan C7 et table de pose](E.pdf#page=6) rapprochés de la [BOM source](../BOM.csv) et de l’export temporaire de positions, 142 repères distincts au recto. Une CTN externe sur J6. Aucune variante DNP. Les 53 exclusions sont intégrées au PCB (TP1–24, TG1–10, TM1–4, JTP1–6, E1–5 et H1–4). [Interface B12](../fabrication/Programmation.md) actualisée pour les codes ISET et les conversions de mesure. Vérification des réseaux de U4, des pogo, des points critiques, de U5.37 à GND et des 34 couleurs et cathodes vers U5. Refaire la calibration par carte. Firmware absent.

- [Stock](../../../STOCK.csv) et [budget A13](A.md). Par carte, 49 résistances 0603 du kit et 16 MLCC. Maximum pour trois montages de 18 par valeur, sur 20 résistances ou 25 condensateurs disponibles. Avant fabrication qualifier les capacités effectives sous tension et température, au moins 1 µF pour chacun des quatre 2,2 µF, 4,7 à 47 µF par groupe BAT et OUT. Vérifier les transitoires sur les 6,3 V. Si insuffisant, rouvrir A avant tout changement.
- Hors kit ±1 %, 4 ou 6 résistances de 120 kΩ et 2 ou 3 de chaque valeur 1,21, 2,43, 3,48 et 8,66 kΩ. Estimation A13 pour ces six pièces par carte de 0,12–0,60 CHF pour deux ou 0,18–0,90 CHF pour trois hors lots et port. Confirmer le shunt R9, les PTC, la sonde, les références génériques des barrettes et LED et le lot de U1. Objectif historique PCB de 2 à 4 CHF les cinq et port de 9 CHF, pochoir à chiffrer. Aucun envoi, devis ou retour CAM. Comparer tout retour fournisseur aux dix fichiers avant accord. Enregistrer date, réponse, devis et lot.

## Mise en service

[Fiche individuelle](E.pdf#page=10) et [contrat firmware](../fabrication/Programmation.md). Commencer par la carte 01. Conserver les verdicts en attente si les critères ou le banc manquent.

**Premier allumage, étapes 3 et 4.** Vers TP1, à environ 25 °C, sans cellule, programmateur ni charge externe, après stabilisation. Banc 5,00 V limité à 100 mA, hors limitation en régime établi. Accepter si tout l’intervalle mesure ± incertitude est dans la plage. En cas de chevauchement d’une borne, suspendre le verdict et affiner la mesure. Hors plage, couper et diagnostiquer.

- **TP2, 4,95 à 5,05 V.** Fenêtre de banc choisie à ±1 % de la consigne pour maîtriser la tension réellement livrée. À la borne basse, 4,95 − 4,63 = 0,32 V au-dessus du seuil maximal VIN-DPM en USB100 avant pertes vers U1 ([TI BQ24074, caractéristiques électriques](https://www.ti.com/lit/ds/symlink/bq24074.pdf)). Elle ne définit pas la plage USB admissible. Contrôler source, câble, J1 et consommation avant de conclure à un défaut de carte.
- **TP7, 3,24 à 3,36 V** avec TP5 entre 4,30 et 4,50 V. [Diodes AP2112-3.3, p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf#page=8) donne 3,30 V ±1,5 % à 4,3 V et 1 à 30 mA, soit ±49,5 mV. À 30 mA, la régulation de ligne de 0,1 %/V ajoute au plus 0,66 mV pour 0,2 V. Fenêtre atelier arrondie vers l’extérieur à ±60 mV pour le tri. Charge réelle du LDO non mesurée, vérifier les conditions avant d’incriminer U2. Ne pas appliquer cette fenêtre en fonctionnement sur batterie.

**Étape 5.** Vérifier le repli sur données absentes puis corrompues sur banc sans cellule. Contrôler TP16 bas, TP12 ≥1,4 V, PB8 et PB9 bas, puis la récupération selon Programmation.md. Le premier étalonnage en décharge et son incertitude doivent être qualifiés avant d’autoriser un point en charge. Ne pas contourner le verrou pour obtenir ce point.

**Étapes 7 et 8.** Réservées au banc autorisé après contrôle du repli et de la calibration. Terminer le premier allumage avant de changer de régime. Utiliser une source USB-C qualifiée avec annonce cohérente et limitation adaptée au protocole du banc, un émulateur isolé limité capable de fournir et d’absorber le courant, une sonde NTC valide et une acquisition simultanée référencée à TP1. Ne jamais relier TP4 ou TP6 à la masse du banc. Si les limites du banc ou du montage ne sont pas établies, rester en attente.

En I-SET, suivre la page 10. Enregistrer TP23, TP16 et TP12 avec le courant de l’émulateur. Vérifier que VLOG reste présent et que U4 ne redémarre pas. Une coupure de VLOG invalide ce test de maintien. Dès perte USB, ARM doit tomber, CE rester inactif jusqu’au nouvel ON et aucune impulsion de recharge ne doit apparaître au retour. Arrêter au moindre réarmement spontané. Vérifier la remise unique à 100 mA et le réarmement volontaire. En qualification, répéter en I-REAL, puis tester séparément le démarrage complet sans émulateur avec ON maintenu, sans autorisation de charge. Conserver les essais de gel logiciel de [B](B.md).

Appliquer la fiche de test sur chaque exemplaire assemblé. Conserver la [matrice B](B.md), les [ADR-037 et 039 à 041](../ADR.md) et les [essais thermiques D](D.md) pour la qualification. Une pointe écrêtée par le banc ne qualifie pas SYS. Aucune garantie de 1,5 A continu.

**Aucun essai physique effectué. Aucune cellule réelle avant validation des protections.** L’accord documentaire ne vaut ni commande ni qualification électrique.
