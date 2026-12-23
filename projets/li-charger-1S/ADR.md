# Décisions techniques (ADR)

Codex ajoute ici les décisions importantes, en 2 à 4 phrases maximum chacune. Aucun ADR pour une décision triviale. Les exemples ci-dessous sont un format, pas des décisions prises.

<!-- Format :
## ADR-001 — Titre (phase A, proposé)
Choix et raison, avec alternative si utile. Conséquence ou risque et source courte si nécessaire.
-->

## ADR-001 — Plafond de charge (A, remplacé par ADR-005)
Le 17 décembre 2026, l’utilisateur retient un plafond matériel de 1,5 A et une consigne nominale maximale proche de 1,35 A. La dispersion de KISET chez TI interdit de garantir ce plafond par une résistance calculée à 1,5 A typique. Le réseau et ses marges restent à valider.

## ADR-002 — Mesure indépendante (A, proposé)
Mesurer le courant signé par shunt dans le trajet commun de la cellule. La sortie ISET ne couvre pas la décharge et CHG seul ne qualifie pas la terminaison (TI SLUS810N §9.3.5.7).

## ADR-003 — Batterie directement sur JST-PH (A, interface acceptée)
Le 17 décembre 2026, l’utilisateur précise que la batterie se débranche sur le PCB en PH 2 voies au pas de 2 mm. Réserver ce format à BAT et étudier séparément la détection de retrait.

## ADR-004 — CH32V203C8T6 (A, proposé)
Le coût indicatif inférieur et les fonctions TKey et USART1 en ROM motivent son étude en priorité. La qualité du curseur, le budget de broches et le premier flash restent à vérifier avant adoption.

## ADR-005 — Retour à 1,5 A de consigne (A, principe accepté, remplace ADR-001)
L’utilisateur accepte une indication approximative saturée à 1,5 A et souhaite confier la limitation au BQ24074. Conserver ISET et ILIM tels que dimensionnés dans le rapport A. La graduation haute indique la consigne, sans garantie de fournir 1,5 A à la cellule.

## ADR-006 — Gel de la consigne et réarmement (A, proposé)
Séparer le réglage en mémoire du registre ISET à effacement asynchrone. Permettre le transfert en OFF avec cellule présente, et exiger une nouvelle séquence OFF puis ON après perte de source. Le modèle A3 teste la logique, la détection physique reste ouverte.

## ADR-007 — Surveillance USB-C (A, proposé)
La fiche TUSB320LAI §7.2.1.2 décrit une lecture à l’attachement. Étudier la surveillance des tensions CC en continu et conditionner la branche haute de 5,62 kΩ à deux indications concordantes. Le coût et la tenue aux transitions restent à vérifier.

## ADR-008 — Convention PH (A, proposé selon photo utilisateur)
Affecter le circuit 1 au noir CELL_NEG et le 2 au rouge CELL_POS selon la vue des contacts et le dessin du PHR-2 JST page 3. La protection inverse reste nécessaire et la polarité des pièces réelles doit être mesurée.

## ADR-009 — Affichage économique (A, proposé)
Deux registres et trois groupes de LED permettent de conserver les deux barres et les quatre états. Vérifier le courant de crête, la luminosité et le routage avant de confirmer cette économie modeste.

## ADR-010 — Détection sur les deux contacts PH (A, contrainte acceptée, solution proposée)
L’utilisateur écarte toute pièce mécanique auxiliaire le 17 décembre 2026. Étudier une impulsion de mesure au shunt et une isolation électronique au repos sous USB. L’étude A5 révèle une défaillance si la commande tarde, interdisant de considérer cette protection comme acquise.

## ADR-011 — Changement de cellule en OFF (A, règle acceptée, remplace la détection rapide d’ADR-010)
Le 17 décembre 2026, l’utilisateur accepte le changement de batterie en OFF et le retour à 100 mA à chaque passage ON → OFF. La présence reste indicative et la sonde active est retirée. Un remplacement non détecté en ON peut conserver l’ancienne consigne. Les protections électriques indépendantes et le réarmement après perte USB restent exigés.

## ADR-012 — Séparer décharge et autorisation de charge (A, proposé)
Étudier une diode idéale LM66100 et un PMOS de charge commandé par le second pôle du curseur CHARGE. Le connecteur PH reste direct. Les essais A7 montrent des impulsions lors d’une inversion rapide et ne permettent pas de qualifier la protection.

## ADR-013 — Alimentation des sorties à batterie basse (A, proposé)
Étudier la mise en commun du TPS63031 pour la logique et la sortie 3V3 et un TPS22950C pour SYS, avec une cible de 350 mA sur SYS seul. Vérifier la tenue du MCU et l’arrêt de charge si la sortie externe est court-circuitée. Voir reports/A.md.

## ADR-014 — Charge bloquée dès la prise PH (A, proposé en remplacement d’ADR-012)
Placer le PMOS d’autorisation avant les condensateurs, avec une Schottky de décharge et une voie de mesure indépendante. Le banc A8 converge au démarrage et réduit les pointes en OFF. Une inversion en pleine conduction demeure dangereuse et la fermeture demande une comparaison préalable des tensions.

## ADR-015 — Qualification indépendante de l’USB et de la NTC (A, proposé)
Alimenter le contrôleur CC depuis VBUS avant l’interrupteur d’entrée et conditionner le démarrage principal à une annonce suffisante. Alimenter la sonde par une référence indépendante de CE et faire agir sa fenêtre directement sur l’autorisation matérielle. Le BYPASS doit être confirmé sur les deux pôles.

## ADR-016 — Simplification (A, proposé, révise ADR-007, 009 et 015)
Confier les 34 LED à l’IS31FL3236A, la détection CC au STUSB4500L et la surveillance de base de la CTN au BQ24074. Le TMUX1511 réduit le nombre de commutateurs et le 74HC273 conserve aussi l’armement. Vérifier les marges de tension des LED, le repli USB et les seuils thermiques avant adoption.

## ADR-017 — Batteries protégées uniquement (A, accepté pour ce périmètre, révise ADR-014)
L’utilisateur accepte de confier les coupures de secours au protecteur intégré à la batterie. Le PCB conserve la régulation, la sécurité de charge, la protection contre l’inversion et la limitation des sorties. Le retrait du BQ29700 et de sa voie de mesure exclut les cellules non protégées.

## ADR-018 — Comparateur et NMOS sur le retour (A, principe accepté, remplace ADR-014)
Reprendre la figure 1 de Maxim APP 4572, avec un TLV7011 alimenté par VLOG et un AO3400A. Le démarrage autonome repose sur la diode interne et impose de vérifier les chemins de retour. Les valeurs proposées et les transitoires restent à qualifier.

## ADR-019 — Seuils de charge et démarrage (A, proposé, révise ADR-016 et précise ADR-018)
TS seul dépasse la plage 0–45 °C visée. Reprendre la fenêtre indépendante d’ADR-015 avec deux comparateurs disponibles. Sous USB valide, OFF bloque aussi le NMOS pour éviter le maintien après retrait. La Schottky de retour réduit la chute au démarrage et impose de contrôler les fuites en inversion.

## ADR-020 — USB-C (A, proposé)
Réserver l’entrée principale aux sources annonçant 1,5 A ou 3 A. La limitation matérielle inclut une marge pour VBUS et l’auxiliaire. Une annonce par défaut laisse la carte sur batterie si disponible.

## ADR-021 — Lecture USB-C par le CH32 (A, principe accepté, remplace ADR-020 et la partie USB d’ADR-016)
Deux Rd et deux entrées ADC remplacent le STUSB4500L, son LDO et le décodeur NOR. EN1 à la masse et EN2 rappelé bas limitent le BQ à 100 mA au démarrage. Deux voies du TMUX isolent les ADC hors tension et deux NMOS reprennent leurs fonctions ISET. Le repli sur baisse d’annonce dépend désormais du firmware et du watchdog interne.

## ADR-022 — LDO commun (A, principe accepté, remplace ADR-013)
Le passage au LDO demandé permet d’utiliser l’AP2112K-3.3TRG1 du stock et de supprimer l’inductance. Conserver les limiteurs de sortie et proposer le TPS3808G30 à 2,79 V pour laisser fonctionner la logique pendant la baisse de 3V3. Le démarrage sur batterie faible dépend de la commande autonome du NMOS avant la libération du reset.

## ADR-023 — Quatre simplifications (A, changements acceptés, révise ADR-015, 016, 019 et 021)
Le 18 décembre 2026, l’utilisateur accepte l’IWDG du CH32 seul et l’entrée USB 5 V directe sans eFuse, avec les trois limiteurs de sortie conservés. L’INA226 mesure aussi VLOG, commun à la sonde et à ses seuils, ce qui supprime la référence externe. Quatre bits ISET suffisent aux 15 graduations. Vérifier le repli sur blocage, l’appel USB et la précision des mesures en B.

## ADR-024 — Mesure interne du courant (A, principe accepté, révise ADR-002 et 023)
Le 18 décembre 2026, l’utilisateur valide la mesure par OPA interne et la calibration logicielle en deux points par UART. L’OPA1 du CH32 reprend la mesure signée avec un shunt de 20 mΩ sur le retour commun du NMOS et de sa diode d’amorçage. La suppression de l’INA226 impose d’étalonner VREFINT et de vérifier la précision sur toute la plage de VDDA. Le TLV9004 reste provisoire pour la tension.

## ADR-025 — Commande directe et alimentation (A, principe accepté, révise ADR-006, 021, 022 et 023)
Le CH32 commande quatre NMOS ISET et reprend le verrouillage logiciel, avec coupure physique de CE en OFF. Suppression du 74HC273, des 74HC08 et 74HC14, du TMUX1511 et du TPS3808. Le PVD interne avertit le firmware mais la coupure du pack ne garantit pas 3 V sur VLOG. Vérifier les transitions USB et l’entrée CC hors tension.

## ADR-026 — Mesures et sonde (A, principe accepté, révise ADR-019 et 024)
OPA2 reprend la tension PH, ce qui libère le TLV9004 et laisse cinq électrodes tactiles. La sonde passe sur TS du BQ avec lecture PA7 pour signaler les défauts et resserrer la plage de charge sans TLV3704. Conserver le TLV7011 qui doit fonctionner avant le démarrage du MCU et le pilote des 34 LED.

## ADR-027 — Sorties discrètes (A, principe accepté, révise ADR-022)
Remplacer les trois interrupteurs de charge intégrés par des commutateurs MOSFET et trois PTC. Les limites d’usage ne sont plus des limites électroniques de courant. La conformité aux §5 et §6 reste à démontrer sous surcharge et court-circuit.

## ADR-028 — Pont de tension sur PA4 (A, remplacé par ADR-030)
Deux résistances de 10 kΩ à 1 % remplacent le soustracteur OPA2. PB10 et PB14 sont libérées, OPA1 conserve la mesure signée. La mesure référencée à GND exige de qualifier la correction de PH−, notamment sous USB en OFF quand le transistor de retour est bloqué.

## ADR-029 — Trois interrupteurs identiques (A, choix accepté)
L’utilisateur retient le MSS22D18 CMS à levier de 2 mm pour les trois commandes, soit 15 pièces pour cinq cartes. Le second pôle de CHARGE utilise son rappel existant en ON pour éviter une liaison directe VBUS–GND. L’utilisateur prévoit de vérifier la coupure avant fermeture, notamment pour NTC.

## ADR-030 — Mesure différentielle du connecteur PH (A, principe accepté, remplace ADR-028)
L’utilisateur retient OPA2 pour mesurer PH+ − PH− même lorsque le retour est bloqué en OFF sous USB. Réaffecter PB14, PB10 et PA4 et ajouter deux 30 kΩ aux deux 10 kΩ existantes. Vérifier la précision après étalonnage et les injections au démarrage et en inversion.

## ADR-031 — Démarrage du CH32 (A, remplacé par ADR-032)
Réserver PB2/BOOT1 à la masse et déplacer le rappel 10 kΩ du réseau CAY16 vers BOOT0 pour démarrer sur Flash sans programmateur. Le pogo BOOT0 permet le passage en ROM. Les références et quantités sont conservées, le libellé de la BOM sera aligné en B.

## ADR-032 — Rappels indépendants du CH32 (A, choix accepté, remplace ADR-031)
Ajouter une résistance 0603 de 10 kΩ à ±1 % entre BOOT0 et GND pour le démarrage autonome. Conserver le rappel 10 kΩ du CAY16 sur PB2/BOOT1 afin de laisser PB2 disponible après démarrage.

## ADR-033 — Schéma sur architecture A et découplage (B, accepté)
Après discussion de la pointe SYS, l’utilisateur demande le schéma sur la base existante. La tenue en défaut reste ouverte sans nouveau limiteur. Trois 10 µF par rail BAT et OUT et quatre 2,2 µF 0805 remplacent les paires de 10 µF et les quatre 1 µF pour garder une marge sous polarisation, à vérifier sur lot.

## ADR-034 — Embase et commandes (B2, MSS22D18 accepté, J1 remplacé par ADR-038, précise ADR-029)
Le [plan fourni](images/MSS22D18.avif) fixe le motif des trois MSS22D18 CMS, communs centraux et pas de 2,5 mm. La proposition de remplacer J1 USB4105 par USB4135-GF-A à six contacts pour la seule alimentation, avec quatre ancrages CMS et sans pions aux dégagements critiques, a été écartée. Vérifier la résistance mécanique du montage et la course des interrupteurs sur lot.

## ADR-035 — Réarmement par TIM1 (B2, accepté, précise ADR-025 et 032)
Conserver le pilotage par le CH32 et câbler PGOOD_N également sur PB12, entrée de coupure asynchrone de TIM1. PA8 commande ARM_REQ via CH1 sans réarmement automatique, PB2 reprend ISET2 après lecture de BOOT1. Appliquer les conditions de réarmement du [rapport B](reports/B.md) dans le firmware.

## ADR-036 — PA4 à haute impédance (B2, accepté, précise ADR-030)
Conserver OPA2 et remplacer ses deux couples de résistances par 120 kΩ et 40,2 kΩ avec 4,7 kΩ de PA4 à GND. Le diviseur limite la tension en inversion même si la sortie de l’amplificateur flotte. Le gain nominal devient 0,335 et la sensibilité aux courants de fuite augmente.

## ADR-037 — Maintien de SYS jusqu’aux essais (B, accepté le 18 décembre 2026)
Après examen du risque de pointe, l’utilisateur conserve le PMOS et le 1206L050YR de SYS, avec 350 mA visés en continu. Le déclassement à 100 mA par changement de PTC est écarté. La tenue en défaut reste à établir sur émulateur limité et dans les limites documentées avant toute cellule réelle. Le 22 décembre 2026, l’utilisateur accepte explicitement le risque résiduel de court-circuit SYS pour cette conception. Les essais et les exigences de protection de la section 6 restent applicables.

## ADR-038 — Connecteur USB-C réutilisable (B3, accepté le 18 décembre 2026, remplace le choix J1 d’ADR-034)
L’utilisateur retient le HRO TYPE-C-31-M-12 et le lot AliExpress de 20 comme piste d’achat. Les quatre ancrages traversants et les lignes USB 2.0 répondent au souhait de réutilisation sur d’autres cartes. Sur ce chargeur, conserver CC1 et CC2 indépendants et laisser les données libres. Vérifier le lot contre le [plan HRO](https://datasheet.lcsc.com/datasheet/pdf/9e56b777c022540fcce7c7f67825f55e.pdf).

## ADR-039 — Maintien des diviseurs CC et TS (B7, accepté le 19 décembre 2026)
L’utilisateur valide le maintien de R1/R4 à 5,36 kΩ, de R2/R5 à 43 kΩ et de R3/R6 à 100 kΩ pour CC1/CC2, ainsi que de R26 à 47 kΩ et R27 à 39 kΩ pour TS. Ces valeurs limitent le courant et préservent les rapports de mesure existants sans ajout de composant. Le calcul 2,04 V / 43 kΩ donne environ 47 µA pour une entrée à zéro aux valeurs nominales, sans établir le courant réellement injecté ni garantir le respect de VDD + 0,3 V. L’utilisateur accepte ce risque résiduel pour poursuivre le développement du prototype. Le contrôle des séquences reste au [plan de vérification B](reports/B.md) avant cellule réelle.

## ADR-040 — Lecture de SW1 par PC15 (B7, accepté le 19 décembre 2026)
L’utilisateur conserve le câblage de B7 avec PC15 en entrée pour lire SW1. La sortie forcée à zéro par une erreur de configuration reste hors du périmètre de protection retenu, car elle constitue un défaut distinct du gel du logiciel. Elle pourrait contourner SW1A si Q11 et Q12 conduisent. L’exigence de [SPEC §2 et §6](SPEC.md) reste applicable, avec vérification de CE haut en OFF même si le programme se fige pendant la charge.

## ADR-041 — Séquencement du comparateur de polarité (B8, accepté le 19 décembre 2026)
L’utilisateur valide le maintien de U3 (TLV7011), Q9 et Q10 dans les deux ordres de branchement USB et batterie. [TI §7.4, pages 15 et 16](https://www.ti.com/lit/ds/symlink/tlv7011.pdf#page=15) autorise 0 à 5,5 V aux entrées pendant la montée de VLOG et spécifie une sortie basse pendant le reset interne. En OFF sous USB, Q10 maintient la grille de Q9 basse. Le contrôle dynamique du retour de batterie reste prévu sur émulateur isolé avant toute cellule réelle.

## ADR-042 — Interfaces de placement C1 (C, accepté le 19 décembre 2026)
Les anneaux de J1 en B8 sont sous le minimum JLCPCB en deux couches. L’utilisateur valide les anneaux de 0,20 mm à perçages inchangés, les cinq électrodes imbriquées, la rangée pogo au pas de 1,27 mm et les cercles de sonde élargis. En C1, les 36 affectations ont été synchronisées sans modification des 128 réseaux ni de la BOM. La validation du placement complet reste distincte.

## ADR-043 — Sondes de multimètre (C2, accepté sur demande du 19 décembre 2026, remplace uniquement les TP de l’ADR-042)
L’utilisateur demande la géométrie inspirée de TPICTTH09N pour centrer la pointe et réduire les dérivations. TP1 à TP24 passent sur une [pastille métallisée](kicad/libs/footprints/Li.pretty/Probe_PTH_090_030.kicad_mod) de 0,90 mm percée à 0,30 mm, sans pâte ni cercle blanc, ouverte des deux côtés et identifiée par signal. L’exclusion de la BOM et du placement machine est vérifiée. Les contacts pogo, les électrodes et les ancrages J1 restent conformes à l’ADR-042.

## ADR-044 — Répartition du placement (C2, non validé, repris par ADR-045)
L’utilisateur n’a pas validé C1 à cause des sondes éloignées et des mesures traversant les bargraphes. C2 propose de placer l’affichage en haut et les prises de mesure à droite, de porter la carte à 98 × 96 mm et d’allonger les passages de puissance pour raccourcir les liaisons sensibles. Les essais locaux de `504a810` laissent à vérifier la chute des rails, la dissipation et le routage global en deux couches.

## ADR-045 — Puissance et références locales (C3, accepté avec C4 le 19 décembre 2026)
C3 conserve la répartition C2 sur 98 × 96 mm, élargit les passages de puissance et rapproche les vias de masse du BQ24074. Les [14 contacts supplémentaires](reports/C.pdf#page=8) sont des pastilles propres au PCB sur des réseaux existants, exclues de la BOM et de la pose. Réserver TG2 au retour R9.2 et TG3 à celui de C11.2. Contrôler la continuité du plan et la dissipation réelle avant usage.

## ADR-046 — Correspondance des 34 sorties LED (A/B9 et C4, accepté le 19 décembre 2026)
L’utilisateur demande la [permutation présentée en C3](reports/C.pdf#page=9) afin de réduire les croisements sans modifier le placement. La nouvelle affectation de 26 cathodes remplace la correspondance séquentielle de A et B8. Le logiciel devra suivre [LED.csv](reports/LED.csv) pour les deux barres, les voyants restant inchangés. L’utilisateur a validé la permutation et le placement C4 sur `a4ae8bf`.

## ADR-047 — Rappels individuels 0603 (A/B10 et C5 acceptés le 20 décembre 2026 sur `cfc6bc1`)
L’utilisateur indique ne pas avoir de réseaux de résistances en stock et demande des résistances individuelles 0603. Chaque voie de RN1 à RN4 devient une 10 kΩ ±1 % parmi R42–57, avec maintien du double rappel sur ISET2/BOOT1 et des états de repos. La [BOM](BOM.csv) passe à 18 résistances de cette valeur et 143 pièces à monter par carte. Le [placement](reports/C.pdf#page=11) rapproche les rappels de leurs broches et décale Q5 et Q7.

## ADR-048 — Commandes et rappel de démarrage (A/B11 et C6 acceptés le 20 décembre 2026 sur `9ce5e6c`)

À la demande de l’utilisateur, permuter PB3 et PB13, exploiter le second pôle de SW3 et échanger PD1 et PB8 selon [MCU.csv](reports/MCU.csv). Remplacer le double rappel de l’ADR-047 par R56 seule de 4,99 kΩ ±1 % en 0603, avec suppression de R45. Le [chevelu](reports/C.pdf#page=2) perd 37 croisements, au prix d’un trajet LOAD_EN plus long et d’un rappel plus éloigné de PB2. Adapter le firmware et vérifier les états au démarrage selon le [rapport B](reports/B.md).

## ADR-049 — Routage sur deux couches (D1 refusé le 21 décembre 2026)

La revue de `6c036e2` a relevé un retour de charge fragmenté, des coupures sous U4 et une réunion prématurée de la prise R31 au plan. D1 est écartée, sans changement aux validations de B11 et C6.

## ADR-050 — Retour et références sur deux couches (D2 accepté, 21 décembre 2026)

Conserver C6 et réserver au verso la bande de retour de 2 mm et le centre de U4. Prolonger l’exclusion de R31 dans R9.2 et protéger le trajet complet des cinq touches. Accepter en contrepartie davantage de transitions sur CC et des liaisons de programmation allongées, avec une surface thermique encore inférieure à l’essai C6. Voir les mesures et limites du [rapport D](reports/D.md).

## ADR-051 — Maintien du routage D2 et du HASL sans plomb (E7 accepté, 22 décembre 2026)

Les trois rapprochements signalés traversent du cuivre continu. L’utilisateur conserve les espacements, les vias couverts de Q13 à Q16 à leur emplacement actuel et la finition HASL sans plomb. La confirmation de la couverture du masque et de la planéité pour les QFN reste à obtenir du fabricant avant commande.

## ADR-052 — Passifs des kits 0603 (A12, refusé le 22 décembre 2026)

La proposition `143a3e6` ajoutait sept résistances pour couvrir cinq cartes avec le stock. L’utilisateur refuse l’augmentation du nombre de composants et précise qu’il assemblera deux ou trois cartes.

## ADR-053 — Deux ou trois montages à effectif constant (A13, accepté le 22 décembre 2026 sur `90b65e6`)

Repartir de E8 avec les mêmes repères et les mêmes capacités nominales, en réservant les [kits](../../STOCK.csv) pour trois montages selon la [BOM](BOM.csv) et le [rapport A13](reports/A.md). Conserver six résistances 0603 hors kit par carte pour les marges de charge et de mesure. Ce choix remplace les valeurs et boîtiers incompatibles des ADR antérieurs, notamment 033, 036, 039, 047 et 048. Reprendre B à E et qualifier les MLCC avant fabrication.
