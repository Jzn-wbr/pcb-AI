# Li-CHARGER 1S · D2 · Assemblage de cinq prototypes

**Carte marquée C6.** Conserver le sachet identifié D2, lot et numéro 01 à 05. Le marquage seul ne distingue pas D1 de D2. Isoler toute carte de provenance incertaine. [Fiche de commande](Commande.md) · [Plan vu du dessus](Plan-C6-1.pdf) · [Contrôle du circuit nu](Controle-D2.pdf).

## Préparer la première carte

USB à gauche, batterie à droite. Tout monter au recto. Utiliser [Reperes.csv](Reperes.csv) pour retrouver chaque pièce de la [BOM](BOM.csv) sur le plan. Les coordonnées sont les ancres KiCad en mm, coin supérieur gauche (100, 55), X vers la droite, Y vers le bas, angles KiCad. Aucune correction pour machine de pose.

- 142 pièces par carte, 710 pour le lot, plus une sonde externe NTC 10 kΩ B3435 par carte sur J6. Aucun DNP prévu. Les 53 autres empreintes sont 38 prises de mesure, six pogo, cinq électrodes et quatre trous. Laisser ces zones libres.
- Confirmer les références génériques et les lots réels avant pose, notamment U1, les capacités effectives, la couleur et le marquage de cathode des LED. Vérifier les trois glissières MSS22D18, levier 2 mm, coupure avant fermeture sur le lot. SW1 commande la charge, SW2 la sonde, SW3 l’affichage.
- Contrôler le circuit nu, masque continu du curseur, contacts dégagés, lumières J1, ponts de masque de U5, vias près de Q13–16 et absence de déformation. Suspendre le montage en cas de doute.

## Déposer, placer, inspecter

1. Vérifier pâte et profil compatibles avec les lots et la plaque. Aucun pochoir fourni. Braser les plages centrales de U1 et U5 à GND. Garder les quatre vias de U1 hors dépôt de pâte ([TI, fig. 12-1](https://www.ti.com/lit/ds/symlink/bq24074.pdf#page=40)). Contrôler le dépôt avant pose.
2. Placer les petits CMS et circuits intégrés avant les pièces hautes. Aligner les repères 1 des boîtiers sur la pastille 1 du plan de cuivre. Vérifier D1 et U1–U5 à la loupe. Q3, Q4, Q6 et Q8 sont des AO3401A, les autres des AO3400A. R9 est le shunt 20 mΩ 1 W. Ne pas ponter ses prises de mesure.
3. Cathode sur pastille 1 pour D2–3 et D4–37. Vérifier chaque couleur avec [LED.csv](LED.csv). J5.1 = BAT−, J5.2 = BAT+. Mesurer le faisceau indépendamment du détrompeur. J2/J3/J4 portent VBUS/SYS/3V3 sur 1 et GND sur 2.
4. Refusion selon le profil retenu. Après refroidissement, inspecter ancrages J1, mouillage, alignement et ponts. Documenter les reprises. Une inspection optique laisse les joints sous boîtier incertains. Prévoir radiographie si disponible et conserver cette réserve pour les essais thermiques.
5. Passer la carte 01 au [contrôle minimal](Test-minimal.md) avant de répéter la pose. Isoler toute anomalie commune, corriger le procédé et recontrôler. Consigner les étapes bloquées par le firmware manquant.
