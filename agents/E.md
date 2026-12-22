# Phase E — Fabrication

## Périmètre

Transformer la révision D validée en un dossier utilisable par le fabricant, l’atelier et le développeur. Figer le commit, la variante, les quantités et la correspondance entre marquage physique et révision livrée. Reprendre les décisions et preuves à jour de A à D. Ne pas refaire les études ni modifier les sources pour adapter un export. En cas de contradiction, identifier le fichier, la révision et l’action bloquée. Rouvrir la phase responsable si la conception doit changer.

## Contrôles avant fabrication

Après validation D, relancer ERC, DRC et parité avec zones remplies. Vérifier Gerbers et Excellon PTH/NPTH de la même révision. Avec Gerbv, relire les fichiers extraits du ZIP final, inspecter chaque cuivre, masque, sérigraphie, contour et perçages. Contrôler superposition, unités, dimensions, origines, alignement et concordance des perçages avec le PCB (nombre et diamètres). Signaler les limites de lecture.

Comparer la géométrie réellement exportée à la carte validée, y compris découpe, lumières orientées, couverture des vias, ouvertures des contacts et zones fonctionnelles. Si le remplissage recalculé diffère, préciser quelle copie a servi et vérifier les différences utiles avant libération. Un rendu seul ne mesure pas un jeu inférieur à sa résolution.

## Dossier fabrication/

- Isoler le ZIP du circuit nu. Vérifier intégrité et liste exacte des couches et fichiers d’usinage, sans doublon ni ancienne révision. Fournir hors ZIP le PDF de contrôle, le STEP si possible et une fiche de commande avec options, dimensions, empilage, finition, tolérances utiles, quantités, marquages, prix estimés ou devis daté et réserves.
- Conserver le format commun de BOM.csv. Ajouter une table par repère reliant à la ligne de BOM, valeur, empreinte et face. Rapprocher les quantités par référence du PCB et de la variante. Expliquer chaque exclusion, accessoire, DNP et référence générique à confirmer. Repérer les manques pour le lot.
- Pour une pose machine ou un pochoir demandé, séparer les exports correspondants. Vérifier les conventions du prestataire, origine, face, rotations, repères de polarité, concordance pose/BOM et ouvertures de pâte, en particulier aux pads exposés. Signaler toute opération manuelle.
- Inclure les trois documents ci-dessous et leurs annexes opérationnelles locales. Tester leur lecture avec le seul dossier livré. Réutiliser les vues et tables validées, vérifier les copies contre leur source et les signaux critiques contre les pastilles finales. Ne pas recopier une ancienne révision. Marquer les éléments sans objet ou manquants et leurs conséquences.

### Assemblage.md

Fournir un plan lisible par face montée avec sens de vue et repères, les contrôles à réception, l’ordre de montage adapté au procédé, les détrompeurs, broches 1, polarités et variantes sensibles. Préciser les contraintes de pâte, de refusion, de reprise et les limites de l’inspection des joints cachés. Identifier la première carte à contrôler avant poursuite du lot.

### Programmation.md

Documenter cible, alimentation, connecteur vu côté carte, sens des lignes, reset, démarrage et récupération. Joindre le tableau broche physique/GPIO/réseau/fonction/sens, niveaux actifs, états sûrs, remappages et conflits. Pour chaque bus, préciser instance, périphériques, adresses I²C sur 7 bits et straps, paramètres et séquences utiles. Donner les conversions, unités, signes, points et conditions de calibration, stockage, relecture, comportement si invalide et contrôle indépendant.

Si disponible, identifier le firmware compatible, les versions des outils et les commandes éprouvées de compilation, écriture et vérification. Sinon séparer la spécification d’interface des opérations impossibles. Ne jamais présenter une image ou une procédure non testée comme validée.

### Test-minimal.md

Prévoir une fiche à renseigner par carte avec identifiant, révisions, opérateur, date, banc et verdict. Pour chaque étape indiquer état initial, stimulus et limites, point et référence de mesure, valeur attendue, critère d’acceptation ou d’arrêt, relevé et action en cas d’écart. Distinguer nominal, tolérance justifiée et limite absolue. Si un critère manque, laisser le verdict concerné en attente.

Séparer inspection, contrôles hors tension, premier allumage limité, programmation, calibration et essai fonctionnel court de la qualification du prototype. Référencer les essais approfondis déjà définis et leurs prérequis sans les rejouer. Batterie réelle seulement après validation des protections.

## Revue et suivi fournisseur

Dans `reports/E.md`, relier livrables, contrôles, limites et décisions en attente. Vérifier les liens et SHA256 des livrables finaux après la dernière modification. Pour une correction documentaire, contrôler les différences et réutiliser les résultats de la même révision inchangée. Ne régénérer que les sorties affectées.

Distinguer accord documentaire, aptitude à commander, autorisation de commande et qualification physique. Pour chaque réserve fournisseur, indiquer localisation, mesure, exigence, question et suite en cas de refus. Après autorisation d’envoi, comparer l’aperçu CAM et les éventuelles corrections aux fichiers remis. Consigner réponse, date, devis et référence de lot quand disponibles. Soumettre tout changement de procédé ou de géométrie avant acceptation. Aucun envoi ni achat automatique.
