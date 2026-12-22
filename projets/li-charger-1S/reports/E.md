# E8 — Dossier de fabrication du 22 décembre 2026

**E8 validée le 22 décembre 2026 sur `1097c54`.** [Gerber.zip](../fabrication/Gerber.zip) ajoute le [pochoir recto](../fabrication/Gerbers/li-charger-1S-F_Paste.gtp) aux neuf fichiers E7 inchangés. Sources KiCad identiques à `138213e`. Export KiCad 9.0.2 avec les mêmes options Gerber et `--layers F.Paste`. Aucun dépôt au verso. Pour la pose manuelle, format proposé sans cadre 150 × 150 mm, épaisseur indicative 0,10 mm. Vérifier le fichier de production du pochoir avant découpe.

Gerbv à 1 270 dpi (0,02 mm par pixel), superposition recto sur cuivre, masque et perçages métallisés. Les 441 ouvertures correspondent aux 445 pastilles de pâte KiCad, dont quatre paires superposées sur J1. Quatre fenêtres par plage thermique de U1 et U5. À cette résolution, aucun dépôt hors cuivre exposé ni sur un trou métallisé. Points de mesure, contacts de programmation et curseur exclus. Archive extraite et comparée octet par octet au dossier, dix entrées à la racine. Les 15 empreintes couvrent aussi le ZIP et le PDF actualisé.

**Dossier E7 validé le 22 décembre 2026 sur `138213e`. Commande suspendue.** [Recto accepté](../images/serigraphie/Recto.png) sur `c17fc03` et [hirondelle](../images/serigraphie/E-Hirondelle.svg) choisie sur `4b54983`. Le [PCB](../kicad/li-charger-1S.kicad_pcb) conserve le routage D2 et le marquage C6. Étiqueter le nouveau lot **D2 / E8**. E5 validée sur `dc3376f` reste disponible dans Git. L’accord couvre les deux sérigraphies, la signature et les fichiers de production.

Le [PDF atelier](E.pdf) montre l’assemblage en couverture, les options de commande p. 2, les vues Gerbv p. 3–5, la pose p. 6–8, l’assemblage et la programmation p. 9 et la fiche de test p. 10. Conserver le brochage du programmateur p. 9, le verso porte uniquement la signature. [Interface firmware](../fabrication/Programmation.md).

### Signature E7

En bas à droite du verso, deux textes KiCad en miroir, hauteur 1 mm, trait 0,16 mm, hors réservation tactile. Le marquage `github : Jzn-wbr/pcb-AI` et `SHA 14823ab3a82e` renvoie au [commit E6 avant signature](https://github.com/Jzn-wbr/pcb-AI/commit/14823ab3a82e303647f3483ff7c58f0e6601840f). Le commit de livraison E7 contient cet ajout. Ne pas confondre le SHA de référence imprimé avec les SHA256 des fichiers livrés.

Par rapport à E6, seul le Gerber B.SilkS change parmi les neuf fichiers. Rendu Gerbv comparé à 508 dpi, différences limitées à la signature. Aucune superposition avec une ouverture, 312 usinages concordants. ERC et DRC avec parité vierges, y compris après remplissage sur copie pour le DRC. PDF p. 1 et 4 actualisé, vérifier la lecture après impression et montage.

### Finition E6 conservée

- Recto, cadre du curseur élargi incluant les valeurs extrêmes, l’unité, le geste et les conditions de réglage. Les deux lignes génériques des points de test ont disparu. Noms des signaux, consignes de sécurité et polarités conservés.
- [Verso vu de l’extérieur](../images/serigraphie/Verso-E7.png), groupe KiCad « Hirondelle - verso » de 252 polygones sur B.SilkS. Les 38 contacts donnent 20 cœurs de fleurs, 17 baies et un œil. Les quatre ancrages de J1 forment les ailes des libellules. Le métal et les soudures auront l’aspect de la finition réelle. Aucun dessin dans la bande des électrodes. Voir [l’étude](C.md#propositions-de-sérigraphie).
- Comparaison des objets KiCad avec `4b54983` identique hors sérigraphie et groupe graphique. Les 507 objets graphiques de sérigraphie coïncident avec la copie choisie. Le classement des tracés change lors de la sauvegarde native. Les deux rendus Gerbv concordent pixel par pixel à 508 dpi avec les propositions acceptées.
- Seuls les deux Gerbers de sérigraphie ont changé dans le dossier Gerbers. Réexport des neuf fichiers, comparaison des sept autres hors dates, relecture du lot final sous Gerbv et vérification des 13 empreintes. Couverture des 264 vias et ouvertures de mesure conservées. ERC et DRC avec parité relancés, DRC également après remplissage sur copie. Résultats vierges. STEP de E5 conservé, sans sérigraphie. Contrôler sur le premier exemplaire la finesse des fleurs, la lisibilité du curseur et sa sensibilité.

Le [plan](E.pdf#page=6) reprend la page 1 de C6 dont D2 conserve le placement. La [table de pose](E.pdf#page=7) rapproche les valeurs et empreintes du PCB des références de BOM, 142 pièces au recto et une sonde séparée. Contrôle des quantités par référence et des 34 cathodes et couleurs avec [les canaux LED](../fabrication/Programmation.md#led). [Le brochage](../fabrication/Programmation.md#brochage) reprend B11. Contrôle ciblé des pastilles de programmation, U4, U5, points de premier allumage et réseau de tension. Utiliser les 120 kΩ et 40,2 kΩ de B11 à la place du réseau initial de A. AD de U5.37 à GND confirme 0x3C sur 7 bits selon [Lumissil, table 1](https://lumissil.com/assets/pdf/core/IS31FL3236A_DS.pdf#page=7).

Les [attributs Git](../../../.gitattributes) préservent les fins de ligne LF des textes livrés pour que les empreintes restent vérifiables sous Windows et Debian. En E4, les neuf fichiers extraits ont été comparés individuellement par SHA256 au contenu du ZIP D2 de E3 `fbe1820` avant son retrait. BOM et STEP inchangés. Restent à définir le format des coefficients et les commandes firmware. Les objectifs d’étalonnage restent à démontrer.

[SPEC §7–10](../SPEC.md) · [routage D2](D.md) validé sur `5aee966` · [accords](../STATE.md).

[Gerbers et perçages](../fabrication/Gerbers/) · [Contrôle recto, verso et perçages](E.pdf#page=3) · [STEP](../fabrication/Li-CHARGER-1S-D2.step) · [BOM](../fabrication/BOM.csv) · [Empreintes numériques](../fabrication/SHA256SUMS). Depuis fabrication/, lancer `sha256sum -c SHA256SUMS`. Dans GerbView de KiCad, charger les huit Gerbers puis les deux fichiers de perçage Excellon PTH et NPTH du même répertoire. [Plan de montage](E.pdf#page=6) et [schéma](B.pdf) pour l’atelier. Pochoir recto inclus. Aucun fichier de placement machine demandé.

## Paramètres et points à confirmer avant commande

Cinq cartes individuelles identiques, FR4 98 × 96 mm, 1,6 mm ±10 %, deux couches 1 oz (35 µm nominaux), fraisage rectangulaire, masque vert et sérigraphie blanche sur les deux faces. Vias couverts des deux côtés, conserver les ouvertures des points de mesure. Éviter tout ajout de numéro sur le curseur, les graduations ou les contacts. Aucun panneau, impédance contrôlée ou remplissage de via requis.

[Capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) relues le 21 décembre. [Profil et limites de C](C.md). Piste minimale 0,12 mm pour 0,10 publié, vias 0,50 ou 0,60 sur 0,30 mm, lumières ≥0,50 mm et longueur ≥2 largeurs satisfaites. J1 à la limite de 0,20 mm près des pions. U5 au pas de 0,40 mm, plages de 0,25 mm, intervalle nominal 0,15 mm, au minimum CMS entre réseaux. Pont vert minimal publié de 0,10 mm. Demander le maintien des ponts et la confirmation de planéité du HASL sans plomb pour les QFN et l’appui sur plaque. Finition retenue le 22 décembre 2026 selon [ADR-051](../ADR.md) — HASL sans plomb. En cas de refus, demander une décision avant tout changement. Vérifier aussi le centrage des pointes après finition.

### Rectificatif des trois espacements

Le 22 décembre 2026, relecture de D2 et du [cuivre recto E7](../fabrication/Gerbers/li-charger-1S-F_Cu.gtl). Ce rectificatif remplace la réserve sur les trois encoches de la page 2 du PDF E7 archivé dans Git. Le calcul initial soustrayait les demi-largeurs à la distance entre axes de deux segments sans tenir compte du cuivre intermédiaire. Les trois intervalles sont occupés par du cuivre du même réseau. Aucun reroutage justifié par ces mesures.

| Réseau | Distance initiale (mm) | Cuivre traversé sur le recto |
|---|---:|---|
| I2C_SDA | 0,155 | Pastille 2 de R39 |
| CC1_ADC6 | 0,200 | Pastille 1 de R3 et raccord horizontal |
| BAT_NEG_CONN | 0,220 | Piste de 0,15 mm vers TP4, raccordée à celle de 1,25 mm |

Contrôle local dans KiCad puis sur le rendu Gerbv à 2 540 dpi (0,01 mm par pixel). Depuis le coin supérieur gauche en mm, x vers la droite et y vers le bas, vérifier x = 46,65 de y = 29,175 à 29,45, y = 34,8 de x = 13,50 à 13,85 et x ≈ 85 de y = 57,05 à 57,97. Cette vérification ne couvre pas tous les espacements de la carte.

**Q13 à Q16 — vias conservés en place selon ADR-051.** Faire confirmer au fabricant la couverture des vias GND proches des pastilles 2. Le bord du trou est à 0,125 mm de la plage CMS. Une ouverture du masque reliant la plage au trou pourrait drainer la brasure. En cas de refus, rouvrir D, refaire la revue et régénérer E. Aucun accord fabricant obtenu.

## Contrôle du lot numérique

- KiCad 9.0.2. [Projet](../kicad/li-charger-1S.kicad_pro) inchangé, [profil actif](../kicad/li-charger-1S.kicad_dru) identique à [l’original](../kicad/rules/JLCPCB-2L-1oz.kicad_dru), SHA256 `292b812a764c76785446b9de5e00c9e76bc58bd4019071f1f99294e81f3874d2`. ERC vierge. DRC avec `--all-track-errors --schematic-parity --exit-code-violations` sur D2 puis après remplissage par ZONE_FILLER sur copie, zéro violation, connexion manquante ou écart de parité. Le recalcul modifie des sommets de polygones. Exports E6 depuis la carte D2 enregistrée avec la nouvelle sérigraphie et ses remplissages validés.
- `kicad-cli pcb export gerbers` avec `--no-x2 --no-netlist --disable-aperture-macros`, cuivre, masque et sérigraphie de chaque face et Edge.Cuts. `pcb export drill --excellon-separate-th --excellon-oval-format alternate`. Gerbers absolus 4.6 et Excellon décimaux en mm, origine commune, sans miroir. Contour X 100 à 198 et Y −151 à −55. Verso retourné uniquement pour le PDF.
- Archive initiale testée et extraite en E1. Gerbv 2.10.0, inspection des neuf couches et superpositions à 508 dpi. Comparaison de chaque centre, diamètre, métallisation et dimension orientée avec pcbnew à 0,001 mm. **306 usinages métallisés** dont 264 vias et 38 points Ø0,30, deux lumières 1,40 × 0,60 et deux 1,70 × 0,60 en G85. **Six NPTH** dont deux Ø0,60 et quatre Ø3,20 aux entraxes 90 × 88 mm.
- Aux centres des 312 usinages, présence du perçage et ouverture de masque selon le type sur les deux faces. Aucun pixel PTH hors cuivre, NPTH sur cuivre ou sérigraphie sur ouverture. Curseur sous masque continu. Résolution de 0,05 mm par pixel, sans tolérances de gravure, recalage ou modification CAM. STEP relu avec Open Cascade, 143 éléments dont la carte. [Modèles simplifiés et licences](C.md), notamment J5, glissières et pad de U1.

## Budget et montage

[Tarif d’appel JLCPCB](https://jlcpcb.com/ads/pcb-prototype) de 2 USD pour cinq cartes éligibles jusqu’à 100 × 100 mm. Objectif de 2 à 4 CHF hors port à confirmer par devis, port suisse indicatif 9 CHF. [Estimation A](A.md) de 7,73 à 34,05 CHF par carte, soit 38,65 à 170,25 CHF pour cinq avant déduction du stock, hors cinq J1, vingt condensateurs 2,2 µF, PCB, port et taxes. Aucun devis ni envoi de fichiers. [BOM source](../BOM.csv) identique à la copie, 142 pièces par carte et sonde externe en sus. Confirmer le lot BQ24074, les capacités effectives, 80 résistances 10 kΩ et cinq 4,99 kΩ 0603 ±1 %.

## Mise en service

E5 complète E4 `2a07854` sans changement des fichiers de production. [Fiche individuelle, p. 10](E.pdf#page=10) et [contrat firmware](../fabrication/Programmation.md). Comparaison des rendus des pages 1 à 9 identiques hors pied de page, relecture de la fiche et vérification des empreintes finales. Aucun essai sur carte.

**Premier allumage, étapes 3 et 4.** Vers TP1, à environ 25 °C, sans cellule, programmateur ni charge externe, après stabilisation. Banc 5,00 V limité à 100 mA, hors limitation en régime établi. Accepter si tout l’intervalle mesure ± incertitude est dans la plage. En cas de chevauchement d’une borne, suspendre le verdict et affiner la mesure. Hors plage, couper et diagnostiquer.

- **TP2, 4,95 à 5,05 V.** Fenêtre de banc choisie à ±1 % de la consigne pour maîtriser la tension réellement livrée. À la borne basse, 4,95 − 4,63 = 0,32 V au-dessus du seuil maximal VIN-DPM en USB100 avant pertes vers U1 ([TI BQ24074, caractéristiques électriques](../sources/bq24074.pdf)). Elle ne définit pas la plage USB admissible. Contrôler source, câble, J1 et consommation avant de conclure à un défaut de carte.
- **TP7, 3,24 à 3,36 V** avec TP5 entre 4,30 et 4,50 V. [Diodes AP2112-3.3, p. 8](https://www.diodes.com/datasheet/download/AP2112.pdf#page=8) donne 3,30 V ±1,5 % à 4,3 V et 1 à 30 mA, soit ±49,5 mV. À 30 mA, la régulation de ligne de 0,1 %/V ajoute au plus 0,66 mV pour 0,2 V. Fenêtre atelier arrondie vers l’extérieur à ±60 mV pour le tri. Charge réelle du LDO non mesurée, vérifier les conditions avant d’incriminer U2. Ne pas appliquer cette fenêtre en fonctionnement sur batterie.

**Étape 5.** Vérifier le repli sur données absentes puis corrompues sur banc sans cellule. Contrôler TP16 bas, TP12 ≥1,4 V, PB8 et PB9 bas, puis la récupération selon Programmation.md. Le premier étalonnage en décharge et son incertitude doivent être qualifiés avant d’autoriser un point en charge. Ne pas contourner le verrou pour obtenir ce point.

**Étapes 7 et 8.** Réservées au banc autorisé après contrôle du repli et de la calibration. Terminer le premier allumage avant de changer de régime. Utiliser une source USB-C qualifiée avec annonce cohérente et limitation adaptée au protocole du banc, un émulateur isolé limité capable de fournir et d’absorber le courant, une sonde NTC valide et une acquisition simultanée référencée à TP1. Ne jamais relier TP4 ou TP6 à la masse du banc. Si les limites du banc ou du montage ne sont pas établies, rester en attente.

En I-SET, suivre la page 10. Enregistrer TP23, TP16 et TP12 avec le courant de l’émulateur. Vérifier que VLOG reste présent et que U4 ne redémarre pas. Une coupure de VLOG invalide ce test de maintien. Dès perte USB, ARM doit tomber, CE rester inactif jusqu’au nouvel ON et aucune impulsion de recharge ne doit apparaître au retour. Arrêter au moindre réarmement spontané. Vérifier la remise unique à 100 mA et le réarmement volontaire. En qualification, répéter en I-REAL, puis tester séparément le démarrage complet sans émulateur avec ON maintenu, sans autorisation de charge. Conserver les essais de gel logiciel de [B](B.md).

Appliquer la fiche de test sur les cinq exemplaires. Conserver la [matrice B](B.md), les [ADR-037 et 039 à 041](../ADR.md) et les [essais thermiques D](D.md) pour la qualification. Une pointe écrêtée par le banc ne qualifie pas SYS. Aucune garantie de 1,5 A continu.

**Aucun essai physique effectué. Aucune cellule réelle avant validation des protections.** L’accord documentaire ne vaut ni commande ni qualification électrique.

## Migration des fichiers KiCad

Le 22 décembre 2026, déplacement depuis `4762d07` vers [kicad/](../kicad/). Seuls les chemins des huit feuilles, les mentions de ces chemins dans le PCB et les deux tables de bibliothèques changent dans les sources KiCad. [PDF B](B.pdf) et [aperçu](../images/B.png) réexportés pour afficher ces chemins. XML KiCad identique hors date et chemins, 128 réseaux. Projet, règles, modèles et géométrie inchangés.

Avec KiCad 9.0.2 sur une copie isolée, neuf feuilles accessibles, ERC, DRC et parité vierges, export STEP de 142 composants. Les sept Gerbers et deux Excellon réexportés concordent hors dates avec E5. Les 13 empreintes de cette livraison historique concordaient. Aucun changement de révision de fabrication ni de réserve fournisseur.
