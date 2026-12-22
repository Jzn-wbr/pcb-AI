# Li-CHARGER 1S · Circuit nu D2 · Commande suspendue

Base KiCad 5aee966, marquage C6. Vérifier depuis ce dossier avec `sha256sum -c SHA256SUMS`. Seul [le ZIP D2](Li-CHARGER-1S-D2.zip) est destiné au fabricant du circuit nu après autorisation. Comparer son aperçu au [PDF](Controle-D2.pdf).

JLCPCB, cinq cartes individuelles identiques 98 × 96 mm, contour rectangulaire fraisé, FR4 1,6 mm ±10 %, deux couches 35 µm nominales, masque vert et sérigraphie blanche recto verso. Vias couverts des deux côtés, points de mesure ouverts. Aucun numéro sur curseur, graduations ou contacts. Pas de panneau ni d’impédance contrôlée. Attendu en CAM, 306 usinages métallisés dont quatre lumières et six usinages non métallisés.

## Questions avant libération

Données E1 du 21 décembre 2026, [capacités fournisseur](https://jlcpcb.com/capabilities/pcb-capabilities). Aucune réponse reçue.

- Acceptez-vous les encoches de même réseau sous 0,25 mm au recto sans modification du cuivre ? Coordonnées en mm depuis le haut gauche, droite et bas positifs. SDA 0,155 à (46,65 / 29,3), CC1 0,200 à (13,7 / 34,8), BAT− 0,220 à (84,5 / 57,5).
- Pouvez-vous maintenir la couverture des vias à 0,125 mm entre trou et plage de Q13–16 et les ponts verts de 0,10 mm au droit des pas fins ? Vérifier aussi J1 à 0,20 mm des pions.
- Le HASL sans plomb convient-il à la planéité nécessaire aux QFN, dont U5 au pas de 0,40 mm ? Sinon demander un devis ENIG et faire approuver l’écart.

En cas de refus géométrique, rouvrir D avant tout nouvel export. Archiver réponse et aperçu CAM avec la révision. Aucun changement CAM accepté d’office.

Objectif de 2 à 4 CHF les cinq PCB hors port, port indicatif 9 CHF. Aucun devis. Confirmer notamment les besoins de 80 résistances 10 kΩ et cinq 4,99 kΩ 0603 ±1 %. Voir [BOM](BOM.csv) pour les statuts de stock.
