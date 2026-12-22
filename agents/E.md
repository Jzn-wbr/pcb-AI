# Phase E — Fabrication

## Périmètre

Transformer la révision D validée en un dossier utilisable par le fabricant, l’atelier et le développeur. Figer le commit, la variante, les quantités et la correspondance entre marquage physique et révision livrée. Reprendre les décisions et preuves à jour de A à D. Ne pas refaire les études ni modifier les sources pour adapter un export. En cas de contradiction, identifier le fichier, la révision et l’action bloquée. Rouvrir la phase responsable si la conception doit changer.

## Contrôles avant fabrication

Après validation D, recalculer les zones sur une copie isolée et relancer ERC, DRC et parité avec les outils natifs de KiCad. Exporter depuis le PCB de `kicad/` vers `fabrication/Gerbers/` à la racine du projet. Vérifier Gerbers et Excellon PTH/NPTH de la même révision. Avec Gerbv, relire les fichiers finaux de `fabrication/Gerbers/`, inspecter chaque cuivre, masque, couche de pâte, sérigraphie, contour et perçages. Contrôler superposition, unités, dimensions, origines, alignement et concordance des perçages avec le PCB (nombre et diamètres). Signaler les limites de lecture.

Comparer la géométrie réellement exportée à la carte validée, y compris découpe, lumières orientées, couverture des vias, ouvertures des contacts et zones fonctionnelles. Si le remplissage recalculé diffère, préciser quelle copie a servi et vérifier les différences utiles avant libération. Quantifier les écarts de remplissage et vérifier leur effet sur les connexions, les jeux et les retours avant de conclure à une régression. Un rendu seul ne mesure pas un jeu inférieur à sa résolution.

Consigner la version et les options d’export KiCad dans le rapport. Pour reproduire un lot, reprendre les mêmes couches, origines, unités, attributs, macros et formats de perçage et de lumières. En cas de différence textuelle, identifier sa cause et comparer la géométrie avant de déclarer un défaut. Distinguer la reproductibilité des exports, la vérification de connectivité sur fichiers et les essais électriques physiques.

Superposer les ouvertures de masque, le cuivre et les perçages de chaque face. Appliquer la règle commune sur les vias couverts. Vérifier les espacements suspects sur le cuivre final en tenant compte de tous les raccords. Pour la sérigraphie, vérifier les règles DRC actives et les ouvertures de masque, puis contrôler les traits fins et les vides des dessins selon les limites d’impression. Les règles de texte ne suffisent pas pour les polygones.

## Dossier fabrication/

- Livrer directement les Gerbers et les perçages Excellon PTH/NPTH dans `fabrication/Gerbers/` pour ouverture dans GerbView de KiCad. Vérifier intégrité et liste exacte des couches et fichiers d’usinage, sans doublon ni ancienne révision.
- Exporter systématiquement dans ce dossier les Gerbers du pochoir pour chaque face recevant de la pâte, même sans commande de pochoir. Utiliser `F.Paste` (`.gtp`) au recto et `B.Paste` (`.gbp`) au verso. Omettre les couches vides. Si aucune face ne reçoit de pâte, le préciser dans le rapport. Vérifier par superposition les ouvertures sur les plages à braser, notamment les pastilles thermiques, et leur absence sur les points de mesure et contacts sans pâte.
- Livrer et versionner aussi `fabrication/Gerber.zip` à côté de `Gerbers/`. Recréer l’archive après chaque modification du lot avec tous les fichiers du dossier, y compris les couches de pâte et les perçages, directement à la racine du ZIP. Extraire sous `/tmp` et vérifier la liste exacte des entrées et l’identité octet par octet avec le dossier. Exclure tout sous-dossier, doublon ou fichier annexe.
- Fournir le STEP si possible et intégrer dans `reports/E.pdf` les vues de contrôle et la fiche de commande avec options, dimensions, empilage, finition, tolérances utiles, quantités, marquages, prix estimés ou devis daté et réserves.
- Conserver le format commun de BOM.csv. Ajouter une table par repère reliant à la ligne de BOM, valeur, empreinte et face. Rapprocher les quantités par référence du PCB et de la variante. Expliquer chaque exclusion, accessoire, DNP et référence générique à confirmer. Repérer les manques pour le lot.
- Pour une pose machine, conserver les fichiers de placement hors du ZIP. Vérifier les conventions du prestataire, origine, face, rotations, repères de polarité, concordance pose/BOM. Signaler toute opération manuelle.
- Limiter la documentation à un rapport de reprise `reports/E.md`, un seul PDF pour les humains `reports/E.pdf` et, pour une carte programmable, `fabrication/Programmation.md` pour l’IA qui développera le firmware. Conserver à côté les fichiers techniques utiles, Gerbers, perçages, BOM, STEP, SHA256SUMS et exports de production demandés. Aucun PDF de contrôle séparé, fiche Markdown supplémentaire ou CSV annexe de documentation.
- Composer E.pdf dans le style de D.pdf avec pagination continue, révision, titres, vues légendées et sens de lecture. Y réunir fiche de commande, réserves fournisseur, contrôle recto/verso et usinages, plan de pose, table des repères par ligne de BOM, assemblage, accès de programmation et fiche de test imprimable sur une page. Réutiliser les vues validées sans anciens cartouches ni renvois périmés. Préserver les détails au zoom.
- Vérifier les tables contre leur source et les signaux critiques contre les pastilles finales. Relire les pages rendues du PDF, contrôler les recadrages, la lisibilité, les liens et les espaces de relevé. Vérifier les liens entre reports/ et fabrication/. Signaler les éléments manquants et leurs conséquences.

### Assemblage dans E.pdf

Fournir un plan lisible par face montée avec sens de vue et repères, les contrôles à réception, l’ordre de montage adapté au procédé, les détrompeurs, broches 1, polarités et variantes sensibles. Préciser les contraintes de pâte, de refusion, de reprise et les limites de l’inspection des joints cachés. Identifier la première carte à contrôler avant poursuite du lot.

### Programmation.md

Intégrer directement les tables GPIO et les correspondances de canaux dans ce fichier autonome. Garder dans E.pdf les informations nécessaires à l’opérateur pour identifier la cible, raccorder, programmer et vérifier la carte.

Documenter cible, alimentation, connecteur vu côté carte, sens des lignes, reset, démarrage et récupération. Joindre le tableau broche physique/GPIO/réseau/fonction/sens, niveaux actifs, états sûrs, remappages et conflits. Pour chaque bus, préciser instance, périphériques, adresses I²C sur 7 bits et straps, paramètres et séquences utiles. Donner les conversions, unités, signes, points et conditions de calibration, stockage, relecture, comportement si invalide et contrôle indépendant.

Si disponible, identifier le firmware compatible, les versions des outils et les commandes éprouvées de compilation, écriture et vérification. Sinon séparer la spécification d’interface des opérations impossibles. Ne jamais présenter une image ou une procédure non testée comme validée.

### Contrôle minimal dans E.pdf

Prévoir une fiche à renseigner par carte avec identifiant, révisions, opérateur, date, banc et verdict. Pour chaque étape indiquer état initial, stimulus et limites, point et référence de mesure, valeur attendue, critère d’acceptation ou d’arrêt, relevé et action en cas d’écart. Distinguer nominal, tolérance justifiée et limite absolue. Si un critère manque, laisser le verdict concerné en attente.

Séparer inspection, contrôles hors tension, premier allumage limité, programmation, calibration et essai fonctionnel court de la qualification du prototype. Référencer les essais approfondis déjà définis et leurs prérequis sans les rejouer. Batterie réelle seulement après validation des protections.

## Revue et suivi fournisseur

Dans `reports/E.md`, relier livrables, contrôles, limites et décisions en attente. Vérifier les liens et SHA256 des livrables finaux, y compris `Gerber.zip` et chaque fichier de `Gerbers/` après la dernière modification. Pour une correction documentaire, contrôler les différences et réutiliser les résultats de la même révision inchangée. Ne régénérer que les sorties affectées.

Distinguer accord documentaire, aptitude à commander, autorisation de commande et qualification physique. Pour chaque réserve fournisseur, indiquer localisation, mesure, exigence, question et suite en cas de refus. Après autorisation d’envoi, comparer l’aperçu CAM et les éventuelles corrections aux fichiers remis. Consigner réponse, date, devis et référence de lot quand disponibles. Soumettre tout changement de procédé ou de géométrie avant acceptation. Aucun envoi ni achat automatique.

## Après validation de E — Finition de la sérigraphie

Une fois le dossier E validé, proposer une dernière revue visuelle des deux faces avant commande. Travailler sur copies. Conserver le dossier validé si l’utilisateur souhaite garder la sérigraphie existante. Respecter les contraintes de SPEC.md et les accords déjà donnés pour chaque face.

- Au recto, regrouper instructions, unités et valeurs dans le cadre de la commande concernée. Préserver la lisibilité après montage, les avertissements, polarités, repères et accès de mesure.
- Au verso, sauf contrainte contraire, proposer plusieurs dessins originaux en sérigraphie blanche sans texte superflu. Partir des ouvertures réelles du masque et du cuivre exposé, y compris les ancrages métallisés. Donner à **chaque zone métallique visible** un rôle dans le dessin. Utiliser la finition comme couleur supplémentaire pour des yeux, cœurs de fleurs, baies, lumières ou autres détails. Un simple cercle autour de chaque contact ne suffit pas. Tenir compte des soudures, des pièces et des vis qui masqueront certains détails.
- Placer les propositions dans `images/serigraphie/`, vues de l’extérieur, avec un comparatif, des détails agrandis et les dessins vectoriels à l’échelle de la carte. Séparer le dessin imprimable du fond et des contacts. Vérifier la correspondance des zones et indiquer les limites de la représentation de la finition. Attendre le choix de l’utilisateur avant intégration.
- Intégrer le choix en objets KiCad éditables et groupés. Ne modifier ni cuivre, ni masque, ni pâte, ni usinage, ni placement pour adapter le dessin. Respecter les distances d’impression, les zones réservées et la fonction tactile. Ne retirer aucune information indispensable.
- Après intégration du dessin, figer dans Git la révision de référence avant marquage. En bas du verso, ajouter discrètement en blanc sur `B.SilkS` les deux lignes `github : Jzn-wbr/pcb-AI` et `SHA <identifiant>`. Vérifier le dépôt et utiliser le SHA abrégé unique de cette révision avec `git rev-parse --short=12 HEAD` sur une base propre. Un commit ne peut pas contenir son propre SHA. Consigner le SHA complet de la base dans `reports/E.md` et distinguer le commit de livraison. Actualiser le marquage si la conception change.
- Contrôler la lecture depuis l’extérieur, la taille et l’épaisseur des caractères, les ouvertures, les fixations avec rondelles, le bord et les réservations tactiles. Comparer le texte du PCB et le rendu Gerbv au dépôt et à la révision visés.
- Comparer le PCB à la révision validée hors sérigraphie. Relancer les contrôles de E et comparer les exports, y compris les couches techniques inchangées. Mettre à jour les vues affectées, les fichiers finaux, SHA256SUMS, le rapport et STATE.md. Soumettre la révision de fabrication corrigée à validation. Le choix du dessin ne vaut pas autorisation d’envoi ou de commande.
