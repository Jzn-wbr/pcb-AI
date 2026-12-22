# Li-CHARGER 1S · D2 · Contrôle individuel

Carte ___ / 05 · lot ___ · date ___ · opérateur ___ · firmware ___ · banc et instruments ___

**Aucune cellule réelle.** Sorties à vide. [Plan recto](Plan-C6-1.pdf). Multimètre, alimentation USB-C de laboratoire limitée, puis adaptateur UART et émulateur isolé capable d’absorber le courant pour les étapes autorisées. Masse commune de mesure sur TP1 uniquement. Ne jamais relier TP4 (BAT−) ou TP6 (SH+) à la terre du banc.

Inscrire la mesure et OK, échec ou en attente. Couper les sources et isoler la carte en cas d’écart, de limitation persistante ou d’échauffement anormal. Ne pas relever la limite pour passer le test. Une valeur nominale sans plage acceptée reste un relevé à examiner.

| Étape et condition | Vérification et critère | Relevé / verdict |
|---|---|---|
| 1 · Hors tension, câbles retirés | [Inspection de montage](Assemblage.md), aucune inversion, aucun pont visible, repères et polarité J5 conformes | ___ |
| 2 · Hors tension, rails déchargés | Continuité J5.2–TP3, J5.1–TP4, JTP1–TP1. Mesurer TP2, TP5 et TP7 vers TP1. Arrêt sur court-circuit franc persistant après stabilisation. Consigner les résistances | ___ |
| 3 · SW1 OFF, SW2 NTC ON, SW3 I-SET, sans batterie | Appliquer 5 V USB-C limités initialement à 100 mA. Relever courant et TP2/TP1 (5 V nominal). Si la source reste en limitation, couper | ___ |
| 4 · Régime établi, référence TP1 | TP5 SYS_RAW entre 4,3 et 4,5 V, TP7 VLOG 3,3 V nominal, TP12 CE ≥ 1,4 V en OFF. Contrôler TP16 ARM bas au reset. Arrêt si charge autorisée | ___ |
| 5 · OFF, alimentation stable | [Programmation](Programmation.md), consigner identification ROM, image et vérification après écriture. En attente du firmware pour la suite | ___ |
| 6 · Après reset, sans cellule, USB valide | 100 mA en I-SET, barres réelles éteintes en absence confirmée. Balayage en OFF puis ON sans geste mémorisé. Retour OFF à 100 mA. CE haut en OFF | ___ |
| 7 · Banc autorisé, émulateur isolé uniquement | Relire la calibration individuelle. À 3,7 V en OFF comparer TP3−TP4 à la lecture firmware, erreur ≤ 20 mV. À un courant indépendant mesuré, comparer le signe et l’écart ≤ 30 mA. Consigner les deux références | ___ |

Les tolérances d’acceptation série de TP2 et TP7 restent à fixer. Les étapes 5 à 7 nécessitent les moyens indiqués dans la fiche de programmation. Ne pas déclencher une charge pour calibrer sur un banc non qualifié.

**Verdict du contrôle minimal** ___ · écarts, reprises et nouvel essai ___ · signature ___

Ce contrôle ne qualifie ni les protections ni le courant soutenu. Avant toute cellule réelle, faire valider séparément sur banc la matrice B et les essais de la spécification §§2–6, notamment inversion dans les deux ordres, défauts des sorties, NTC, perte USB et réarmement, coupure du pack, blocage logiciel et thermique. Risque SYS encore ouvert. Aucun essai destructif dans cette fiche.
